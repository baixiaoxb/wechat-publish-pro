#!/bin/bash
# 微信公众号手动发布测试脚本

set -e

echo "============================================================"
echo "微信公众号 - 手动发布测试"
echo "============================================================"

# 获取 access_token
echo ""
echo "[1/5] 获取 access_token..."
TOKEN=$(cat ~/.openclaw/wechat_token.json | python3 -c "import sys,json; print(json.load(sys.stdin)['token'])")
echo "✅ Token: ${TOKEN:0:20}...${TOKEN: -10}"

# 创建测试图片
echo ""
echo "[2/5] 创建测试图片..."
python3 << 'PYTHON'
from PIL import Image
import os

# 封面图
cover = Image.new('RGB', (800, 600), color='blue')
cover.save('/tmp/wechat_cover_test.jpg', 'JPEG')
print(f"✅ 封面图：/tmp/wechat_cover_test.jpg ({os.path.getsize('/tmp/wechat_cover_test.jpg')/1024:.1f}KB)")

# 正文图片
content = Image.new('RGB', (800, 600), color='green')
content.save('/tmp/wechat_content_test.jpg', 'JPEG')
print(f"✅ 正文图：/tmp/wechat_content_test.jpg ({os.path.getsize('/tmp/wechat_content_test.jpg')/1024:.1f}KB)")
PYTHON

# 上传封面图（永久素材）
echo ""
echo "[3/5] 上传封面图（永久素材）..."
COVER_RESULT=$(curl -s "https://api.weixin.qq.com/cgi-bin/material/add_material?access_token=$TOKEN&type=image" \
  -F "media=@/tmp/wechat_cover_test.jpg")

COVER_MEDIA_ID=$(echo $COVER_RESULT | python3 -c "import sys,json; print(json.load(sys.stdin).get('media_id', ''))")
COVER_URL=$(echo $COVER_RESULT | python3 -c "import sys,json; print(json.load(sys.stdin).get('url', ''))")

if [ -n "$COVER_MEDIA_ID" ]; then
    echo "✅ 封面图上传成功"
    echo "   Media ID: $COVER_MEDIA_ID"
    echo "   URL: ${COVER_URL:0:60}..."
else
    echo "❌ 封面图上传失败"
    echo "   返回：$COVER_RESULT"
    exit 1
fi

# 上传正文图片
echo ""
echo "[4/5] 上传正文图片..."
CONTENT_RESULT=$(curl -s "https://api.weixin.qq.com/cgi-bin/media/uploadimg?access_token=$TOKEN" \
  -F "media=@/tmp/wechat_content_test.jpg")

CONTENT_URL=$(echo $CONTENT_RESULT | python3 -c "import sys,json; print(json.load(sys.stdin).get('url', ''))")

if [ -n "$CONTENT_URL" ]; then
    echo "✅ 正文图上传成功"
    echo "   URL: ${CONTENT_URL:0:60}..."
else
    echo "❌ 正文图上传失败"
    echo "   返回：$CONTENT_RESULT"
    exit 1
fi

# 保存到草稿箱
echo ""
echo "[5/5] 保存到草稿箱..."

# 使用 Python 构建 JSON（避免 bash 转义问题）
python3 << PYTHON_SAVE
import requests
import json
import os

token = "$TOKEN"
cover_media_id = "$COVER_MEDIA_ID"
content_url = "$CONTENT_URL"
timestamp = "$(date '+%Y-%m-%d %H:%M:%S')"

url = f"https://api.weixin.qq.com/cgi-bin/draft/add?access_token={token}"

data = {
    "articles": [{
        "title": f"手动测试发布 - $(date '+%m-%d %H:%M')",
        "author": "OpenClaw",
        "digest": "手动测试发布流程验证",
        "content": f"<section><h1>手动测试文章</h1><p>测试时间：{timestamp}</p><img src=\"{content_url}\"/><p>✅ 测试完成！</p></section>",
        "thumb_media_id": cover_media_id,
        "show_cover_pic": 1
    }]
}

resp = requests.post(url, json=data)
result = resp.json()

if result.get('media_id'):
    print(f"✅ 草稿保存成功")
    print(f"   Media ID: {result['media_id']}")
    # 输出 media_id 给 bash
    with open('/tmp/wechat_draft_media_id.txt', 'w') as f:
        f.write(result['media_id'])
else:
    print(f"❌ 草稿保存失败：{result.get('errmsg')}")
    with open('/tmp/wechat_draft_error.txt', 'w') as f:
        f.write(json.dumps(result))
    exit(1)
PYTHON_SAVE

# 读取 Python 保存的 media_id
if [ -f /tmp/wechat_draft_media_id.txt ]; then
    DRAFT_MEDIA_ID=$(cat /tmp/wechat_draft_media_id.txt)
    echo "   Media ID: $DRAFT_MEDIA_ID"
    echo ""
    echo "============================================================"
    echo "🎉 测试完成！"
    echo "============================================================"
    echo ""
    echo "下一步操作:"
    echo "1. 登录 https://mp.weixin.qq.com"
    echo "2. 进入 草稿箱"
    echo "3. 找到文章：手动测试发布 - $(date '+%m-%d %H:%M')"
    echo "4. 点击预览 → 发送到手机查看"
    echo "5. 确认无误后可以群发"
    echo ""
    
    # 保存结果
    RESULT_FILE="/tmp/wechat_test_result_$(date +%Y%m%d_%H%M%S).json"
    cat > $RESULT_FILE << EOF
{
  "test_time": "$(date -Iseconds)",
  "cover_media_id": "$COVER_MEDIA_ID",
  "cover_url": "$COVER_URL",
  "content_url": "$CONTENT_URL",
  "draft_media_id": "$DRAFT_MEDIA_ID"
}
EOF
    echo "📄 结果已保存：$RESULT_FILE"
    
    # 清理临时文件
    rm -f /tmp/wechat_draft_media_id.txt
else
    echo "❌ 草稿保存失败"
    if [ -f /tmp/wechat_draft_error.txt ]; then
        cat /tmp/wechat_draft_error.txt
    fi
    exit 1
fi

# 清理测试文件
echo ""
echo "🧹 清理测试文件..."
rm -f /tmp/wechat_cover_test.jpg /tmp/wechat_content_test.jpg
echo "✅ 清理完成"
