#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信公众号 - 上传图文消息图片
接口文档：https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_uploadimage.html
"""

import requests
import json
import os
import sys
from datetime import datetime
from pathlib import Path

# 微信 API 配置
WECHAT_API = {
    "token_url": "https://api.weixin.qq.com/cgi-bin/token",
    "upload_url": "https://api.weixin.qq.com/cgi-bin/media/uploadimg"
}

# 凭证缓存文件
TOKEN_CACHE_FILE = Path.home() / ".openclaw" / "wechat_token.json"


def get_access_token(appid=None, appsecret=None):
    """
    获取 access_token（带缓存）
    
    Args:
        appid: 公众号 AppID
        appsecret: 公众号 AppSecret
    
    Returns:
        str: access_token
    """
    # 尝试从配置文件读取
    if not appid or not appsecret:
        config_file = Path.home() / ".openclaw" / "credentials" / "wechat.json"
        if config_file.exists():
            with open(config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
                account = config.get("accounts", {}).get("default", {})
                appid = account.get("appId")
                appsecret = account.get("appSecret")
    
    if not appid or not appsecret:
        print("❌ 错误：缺少 AppID 或 AppSecret")
        print("请在 ~/.openclaw/credentials/wechat.json 中配置")
        sys.exit(1)
    
    # 检查缓存
    if TOKEN_CACHE_FILE.exists():
        try:
            with open(TOKEN_CACHE_FILE, 'r', encoding='utf-8') as f:
                cache = json.load(f)
                # 有效期 2 小时，提前 5 分钟刷新
                if datetime.now().timestamp() - cache.get("time", 0) < 7000:
                    print(f"✅ 使用缓存的 access_token")
                    return cache.get("token")
        except Exception as e:
            print(f"⚠️ 读取缓存失败：{e}")
    
    # 获取新 token
    print("🔄 获取新的 access_token...")
    params = {
        "grant_type": "client_credential",
        "appid": appid,
        "secret": appsecret
    }
    
    try:
        response = requests.get(WECHAT_API["token_url"], params=params, timeout=10)
        result = response.json()
        
        if "access_token" in result:
            token = result["access_token"]
            expires_in = result.get("expires_in", 7200)
            
            # 保存缓存
            cache_data = {
                "token": token,
                "time": datetime.now().timestamp(),
                "expires_in": expires_in
            }
            with open(TOKEN_CACHE_FILE, 'w', encoding='utf-8') as f:
                json.dump(cache_data, f, ensure_ascii=False, indent=2)
            
            print(f"✅ access_token 获取成功 (有效期 {expires_in}秒)")
            return token
        else:
            print(f"❌ 获取 access_token 失败：{result}")
            sys.exit(1)
    except Exception as e:
        print(f"❌ 请求失败：{e}")
        sys.exit(1)


def compress_image(image_path, max_size=1024*1024):
    """
    压缩图片到 1MB 以内
    
    Args:
        image_path: 图片路径
        max_size: 最大字节数 (默认 1MB)
    
    Returns:
        BytesIO: 压缩后的图片数据
    """
    try:
        from PIL import Image
        import io
        
        img = Image.open(image_path)
        
        # 转换为 RGB (处理 PNG 透明通道)
        if img.mode in ('RGBA', 'LA', 'P'):
            img = img.convert('RGB')
        
        # 调整质量直到小于 1MB
        quality = 95
        while True:
            buffer = io.BytesIO()
            img.save(buffer, format='JPEG', quality=quality, optimize=True)
            size = buffer.tell()
            
            if size <= max_size or quality <= 10:
                print(f"✅ 图片压缩完成：{size/1024:.1f}KB (质量：{quality}%)")
                buffer.seek(0)
                return buffer
            
            quality -= 5
            
    except ImportError:
        print("⚠️ 未安装 Pillow 库，跳过压缩")
        print("安装：pip install Pillow")
        
        # 返回原始文件
        with open(image_path, 'rb') as f:
            import io
            return io.BytesIO(f.read())
    except Exception as e:
        print(f"⚠️ 压缩失败：{e}，使用原始图片")
        with open(image_path, 'rb') as f:
            import io
            return io.BytesIO(f.read())


def upload_image(access_token, image_path, compress=True):
    """
    上传图文消息图片
    
    Args:
        access_token: 接口调用凭证
        image_path: 本地图片路径
        compress: 是否自动压缩
    
    Returns:
        dict: 包含图片 URL 的响应数据
    """
    # 检查文件
    if not os.path.exists(image_path):
        print(f"❌ 文件不存在：{image_path}")
        return None
    
    # 检查文件大小
    file_size = os.path.getsize(image_path)
    if file_size > 1024 * 1024 and compress:
        print(f"⚠️ 图片超过 1MB ({file_size/1024:.1f}KB)，正在压缩...")
        image_data = compress_image(image_path)
        files = {
            'media': ('image.jpg', image_data, 'image/jpeg')
        }
    elif file_size > 1024 * 1024:
        print(f"❌ 图片超过 1MB ({file_size/1024:.1f}KB)，请使用 compress=True 或手动压缩")
        return None
    else:
        print(f"✅ 图片大小：{file_size/1024:.1f}KB")
        files = {
            'media': open(image_path, 'rb')
        }
    
    # 上传
    url = f"{WECHAT_API['upload_url']}?access_token={access_token}"
    
    try:
        print(f"🚀 正在上传图片...")
        # 图片上传使用 multipart/form-data，不需要特殊处理 Unicode
        response = requests.post(url, files=files, timeout=30)
        result = response.json()
        
        if result.get('errcode') == 0 or 'url' in result:
            image_url = result.get('url')
            print(f"✅ 上传成功！")
            print(f"📷 图片 URL: {image_url}")
            return {
                "success": True,
                "url": image_url,
                "errcode": 0,
                "errmsg": "ok"
            }
        else:
            errcode = result.get('errcode', 'Unknown')
            errmsg = result.get('errmsg', 'Unknown error')
            print(f"❌ 上传失败：{errcode} - {errmsg}")
            
            # 错误码解释
            if errcode == 40005:
                print("💡 提示：图片格式不对，仅支持 JPG/PNG")
            elif errcode == 40009:
                print("💡 提示：图片太大，超过 1MB")
            elif errcode == 40001:
                print("💡 提示：access_token 无效")
            
            return {
                "success": False,
                "errcode": errcode,
                "errmsg": errmsg
            }
    except Exception as e:
        print(f"❌ 请求失败：{e}")
        return {
            "success": False,
            "errcode": -1,
            "errmsg": str(e)
        }
    finally:
        # 关闭文件
        try:
            if 'media' in files:
                media_file = files['media']
                if isinstance(media_file, tuple) and len(media_file) > 1:
                    if hasattr(media_file[1], 'close'):
                        media_file[1].close()
                elif hasattr(media_file, 'close'):
                    media_file.close()
        except:
            pass


def batch_upload_images(access_token, image_paths, compress=True):
    """
    批量上传图片
    
    Args:
        access_token: 接口调用凭证
        image_paths: 图片路径列表
        compress: 是否自动压缩
    
    Returns:
        list: 图片 URL 列表
    """
    urls = []
    
    for i, path in enumerate(image_paths, 1):
        print(f"\n[{i}/{len(image_paths)}] 处理：{path}")
        result = upload_image(access_token, path, compress)
        
        if result and result.get('success'):
            urls.append(result['url'])
        else:
            print(f"⚠️ 跳过失败图片：{path}")
    
    return urls


def main():
    """命令行入口"""
    import argparse
    
    parser = argparse.ArgumentParser(description='微信公众号图片上传工具')
    parser.add_argument('images', nargs='+', help='图片文件路径')
    parser.add_argument('--no-compress', action='store_true', help='不自动压缩图片')
    parser.add_argument('--output', '-o', help='输出 JSON 文件路径')
    parser.add_argument('--token', '-t', help='access_token (不传则自动获取)')
    
    args = parser.parse_args()
    
    print(f"\n{'='*60}")
    print(f"微信公众号 - 上传图文消息图片")
    print(f"{'='*60}")
    
    # 获取 token
    access_token = args.token if args.token else get_access_token()
    
    # 上传图片
    if len(args.images) == 1:
        result = upload_image(access_token, args.images[0], not args.no_compress)
        
        # 输出结果
        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                json.dump(result, f, ensure_ascii=False, indent=2)
            print(f"📄 结果已保存到：{args.output}")
        
        sys.exit(0 if result.get('success') else 1)
    else:
        urls = batch_upload_images(access_token, args.images, not args.no_compress)
        
        result = {
            "success": True,
            "count": len(urls),
            "urls": urls
        }
        
        # 输出结果
        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                json.dump(result, f, ensure_ascii=False, indent=2)
            print(f"\n📄 结果已保存到：{args.output}")
        
        print(f"\n{'='*60}")
        print(f"✅ 上传完成：{len(urls)}/{len(args.images)} 张")
        print(f"{'='*60}")
        
        sys.exit(0)


if __name__ == "__main__":
    main()
