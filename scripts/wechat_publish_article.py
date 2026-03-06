#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信公众号 - 完整文章发布流程
包含：图片上传 + 图文内容编写 + 保存到草稿箱 + 预览/群发
"""

import requests
import json
import os
import sys
from datetime import datetime
from pathlib import Path

# 导入图片上传模块
from wechat_upload_image import get_access_token, upload_image

# 导入 Markdown 转 HTML 模块
from wechat_markdown_to_html import markdown_to_html

# 微信 API 配置 - 永久素材
WECHAT_MATERIAL_API = "https://api.weixin.qq.com/cgi-bin/material/add_material"

# 微信 API 配置
WECHAT_API = {
    "token_url": "https://api.weixin.qq.com/cgi-bin/token",
    "upload_url": "https://api.weixin.qq.com/cgi-bin/media/uploadimg",
    "draft_add_url": "https://api.weixin.qq.com/cgi-bin/draft/add",
    "draft_update_url": "https://api.weixin.qq.com/cgi-bin/draft/update",
    "draft_get_url": "https://api.weixin.qq.com/cgi-bin/draft/get",
    "preview_url": "https://api.weixin.qq.com/cgi-bin/message/wxopen/template/preview",
    "publish_url": "https://api.weixin.qq.com/cgi-bin/freepublish/submit"
}


class WechatPublisher:
    """微信公众号发布器"""
    
    def __init__(self, appid=None, appsecret=None):
        """
        初始化发布器
        
        Args:
            appid: 公众号 AppID
            appsecret: 公众号 AppSecret
        """
        self.appid = appid
        self.appsecret = appsecret
        self.access_token = None
        self.uploaded_images = {}  # 本地路径 -> 微信 URL 映射
    
    def get_token(self):
        """获取 access_token"""
        if not self.access_token:
            self.access_token = get_access_token(self.appid, self.appsecret)
        return self.access_token
    
    def upload_images(self, image_paths, compress=True):
        """
        批量上传图片
        
        Args:
            image_paths: 图片路径列表
            compress: 是否自动压缩
        
        Returns:
            dict: {本地路径：微信 URL}
        """
        token = self.get_token()
        
        for path in image_paths:
            if path not in self.uploaded_images:
                print(f"📷 上传图片：{path}")
                result = upload_image(token, path, compress)
                
                if result and result.get('success'):
                    self.uploaded_images[path] = result['url']
                    print(f"   ✅ {result['url'][:50]}...")
                else:
                    print(f"   ❌ 失败：{result.get('errmsg', 'Unknown')}")
        
        return self.uploaded_images
    
    def replace_image_urls(self, content, image_map):
        """
        替换内容中的图片路径为微信 URL
        
        Args:
            content: Markdown 或 HTML 内容
            image_map: {本地路径：微信 URL}
        
        Returns:
            str: 替换后的 HTML 内容
        """
        import re
        
        # 简单的 Markdown 转 HTML
        html = content
        
        # 替换图片路径
        for local_path, wechat_url in image_map.items():
            filename = os.path.basename(local_path)
            # 替换 Markdown 图片语法
            html = html.replace(f"]({local_path})", f"]({wechat_url})")
            html = html.replace(f"]({filename})", f"]({wechat_url})")
            # 替换 HTML img 标签
            html = html.replace(f'src="{local_path}"', f'src="{wechat_url}"')
            html = html.replace(f'src="{filename}"', f'src="{wechat_url}"')
        
        # Markdown 转 HTML（简单版本）
        html = self._markdown_to_html(html)
        
        return html
    
    def _markdown_to_html(self, markdown_text):
        """
        Markdown 转 HTML（使用优化版本）
        
        Args:
            markdown_text: Markdown 文本
        
        Returns:
            str: HTML 文本
        """
        return markdown_to_html(markdown_text)
    
    def upload_permanent_material(self, image_path):
        """
        上传永久素材（用于封面图 thumb_media_id）
        
        Args:
            image_path: 图片路径
        
        Returns:
            str: media_id
        """
        token = self.get_token()
        url = f"{WECHAT_MATERIAL_API}?access_token={token}&type=image"
        
        try:
            with open(image_path, 'rb') as f:
                files = {'media': f}
                response = requests.post(url, files=files, timeout=30)
                result = response.json()
                
                if result.get('media_id'):
                    print(f"✅ 永久素材上传成功：{result['media_id'][:30]}...")
                    return result['media_id']
                else:
                    print(f"⚠️ 永久素材上传失败：{result.get('errmsg')}")
                    return None
        except Exception as e:
            print(f"⚠️ 永久素材上传失败：{e}")
            return None
    
    def create_article_content(self, title, author, digest, markdown_content, image_map=None, cover_image_path=None):
        """
        创建图文消息内容
        
        Args:
            title: 文章标题
            author: 作者
            digest: 摘要
            markdown_content: Markdown 格式的内容
            image_map: {本地图片路径：微信 URL}
            cover_image_path: 封面图路径（用于 thumb_media_id）
        
        Returns:
            dict: 符合微信 API 格式的内容
        """
        # 替换图片 URL
        if image_map:
            html_content = self.replace_image_urls(markdown_content, image_map)
        else:
            html_content = self._markdown_to_html(markdown_content)
        
        article = {
            "title": title,
            "author": author,
            "digest": digest,
            "content": html_content,
            "show_cover_pic": 0,
            "need_open_comment": 0,
            "only_fans_can_comment": 0
        }
        
        # 如果有封面图，上传永久素材并设置 thumb_media_id
        if cover_image_path and os.path.exists(cover_image_path):
            print(f"📷 上传封面图：{cover_image_path}")
            thumb_media_id = self.upload_permanent_material(cover_image_path)
            if thumb_media_id:
                article['thumb_media_id'] = thumb_media_id
                article['show_cover_pic'] = 1
                print(f"   ✅ thumb_media_id: {thumb_media_id[:30]}...")
        
        return article
    
    def add_to_draft(self, article_data):
        """
        保存到草稿箱
        
        Args:
            article_data: 文章内容（dict）
        
        Returns:
            dict: 返回结果（包含 media_id）
        """
        token = self.get_token()
        url = f"{WECHAT_API['draft_add_url']}?access_token={token}"
        
        data = {
            "articles": [article_data]
        }
        
        print(f"💾 保存到草稿箱...")
        print(f"   标题：{article_data.get('title', 'N/A')}")
        print(f"   作者：{article_data.get('author', 'N/A')}")
        
        try:
            # 使用 json.dumps 确保 ensure_ascii=False，保留中文和 emoji
            import json as json_module
            response = requests.post(
                url,
                data=json_module.dumps(data, ensure_ascii=False).encode('utf-8'),
                headers={'Content-Type': 'application/json; charset=utf-8'},
                timeout=30
            )
            result = response.json()
            
            if result.get('errcode') == 0 or 'media_id' in result:
                media_id = result.get('media_id')
                print(f"✅ 保存成功！")
                print(f"   Media ID: {media_id}")
                
                return {
                    "success": True,
                    "media_id": media_id,
                    "result": result
                }
            else:
                errcode = result.get('errcode', 'Unknown')
                errmsg = result.get('errmsg', 'Unknown error')
                print(f"❌ 保存失败：{errcode} - {errmsg}")
                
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
    
    def update_draft(self, media_id, article_data, index=0):
        """
        更新草稿
        
        Args:
            media_id: 草稿 media_id
            article_data: 新的文章内容
            index: 文章索引（多图文时）
        
        Returns:
            dict: 返回结果
        """
        token = self.get_token()
        url = f"{WECHAT_API['draft_update_url']}?access_token={token}"
        
        data = {
            "media_id": media_id,
            "index": index,
            "articles": article_data
        }
        
        print(f"🔄 更新草稿...")
        
        try:
            response = requests.post(url, json=data, timeout=30)
            result = response.json()
            
            if result.get('errcode') == 0:
                print(f"✅ 更新成功！")
                return {"success": True, "result": result}
            else:
                print(f"❌ 更新失败：{result.get('errmsg')}")
                return {"success": False, "result": result}
        except Exception as e:
            print(f"❌ 请求失败：{e}")
            return {"success": False, "error": str(e)}
    
    def preview(self, media_id, to_user, article_data=None):
        """
        预览
        
        Args:
            media_id: 草稿 media_id
            to_user: 预览者微信号
            article_data: 可选，用于临时创建预览
        
        Returns:
            dict: 返回结果
        """
        token = self.get_token()
        url = f"{WECHAT_API['preview_url']}?access_token={token}"
        
        # 如果有 article_data，先保存到临时草稿
        if article_data:
            draft_result = self.add_to_draft(article_data)
            if draft_result.get('success'):
                media_id = draft_result['media_id']
            else:
                return draft_result
        
        data = {
            "media_id": media_id,
            "touser": to_user
        }
        
        print(f"📱 发送预览到：{to_user}")
        
        try:
            response = requests.post(url, json=data, timeout=30)
            result = response.json()
            
            if result.get('errcode') == 0:
                print(f"✅ 预览已发送！")
                return {"success": True, "result": result}
            else:
                print(f"❌ 预览失败：{result.get('errmsg')}")
                return {"success": False, "result": result}
        except Exception as e:
            print(f"❌ 请求失败：{e}")
            return {"success": False, "error": str(e)}
    
    def publish(self, media_id, group_id=None):
        """
        群发
        
        Args:
            media_id: 草稿 media_id
            group_id: 分组 ID（None 表示全部用户）
        
        Returns:
            dict: 返回结果
        """
        token = self.get_token()
        url = f"{WECHAT_API['publish_url']}?access_token={token}"
        
        data = {
            "media_id": media_id,
            "group_id": group_id if group_id else 0  # 0 表示全部用户
        }
        
        print(f"📢 群发消息...")
        
        try:
            response = requests.post(url, json=data, timeout=30)
            result = response.json()
            
            if result.get('errcode') == 0:
                publish_id = result.get('publish_id')
                print(f"✅ 群发成功！")
                print(f"   Publish ID: {publish_id}")
                
                return {
                    "success": True,
                    "publish_id": publish_id,
                    "result": result
                }
            else:
                print(f"❌ 群发失败：{result.get('errmsg')}")
                return {"success": False, "result": result}
        except Exception as e:
            print(f"❌ 请求失败：{e}")
            return {"success": False, "error": str(e)}
    
    def publish_full(self, title, author, digest, markdown_content, image_paths=None, 
                     cover_image_path=None, preview_to=None, auto_publish=False):
        """
        完整发布流程
        
        Args:
            title: 文章标题
            author: 作者
            digest: 摘要
            markdown_content: Markdown 内容
            image_paths: 正文图片路径列表
            cover_image_path: 封面图路径（第一张图片将用作封面）
            preview_to: 预览微信号（可选）
            auto_publish: 是否自动群发（默认 False）
        
        Returns:
            dict: 发布结果
        """
        print(f"\n{'='*60}")
        print(f"微信公众号 - 文章发布流程")
        print(f"{'='*60}")
        
        # 步骤 1: 上传图片
        if image_paths:
            print(f"\n[步骤 1] 上传图片 ({len(image_paths)}张)...")
            self.upload_images(image_paths)
        
        # 确定封面图
        final_cover_path = cover_image_path
        if not final_cover_path and image_paths:
            # 使用第一张图片作为封面
            final_cover_path = image_paths[0]
            print(f"ℹ️  使用第一张图片作为封面：{final_cover_path}")
        
        # 步骤 2: 创建文章内容
        print(f"\n[步骤 2] 创建文章内容...")
        article_data = self.create_article_content(
            title=title,
            author=author,
            digest=digest,
            markdown_content=markdown_content,
            image_map=self.uploaded_images,
            cover_image_path=final_cover_path
        )
        
        # 步骤 3: 保存到草稿箱
        print(f"\n[步骤 3] 保存到草稿箱...")
        draft_result = self.add_to_draft(article_data)
        
        if not draft_result.get('success'):
            print(f"\n❌ 发布流程中断：保存草稿失败")
            return draft_result
        
        media_id = draft_result['media_id']
        
        # 步骤 4: 预览（可选）
        if preview_to:
            print(f"\n[步骤 4] 发送预览...")
            preview_result = self.preview(media_id, preview_to)
            
            if not preview_result.get('success'):
                print(f"\n⚠️ 预览发送失败，但草稿已保存")
        
        # 步骤 5: 群发（可选）
        if auto_publish:
            print(f"\n[步骤 5] 群发消息...")
            publish_result = self.publish(media_id)
            
            if publish_result.get('success'):
                print(f"\n{'='*60}")
                print(f"✅ 发布完成！")
                print(f"   Media ID: {media_id}")
                print(f"   Publish ID: {publish_result.get('publish_id')}")
                print(f"{'='*60}")
                return {
                    "success": True,
                    "stage": "published",
                    "media_id": media_id,
                    "publish_id": publish_result.get('publish_id'),
                    "draft_result": draft_result,
                    "publish_result": publish_result
                }
            else:
                return {
                    "success": False,
                    "stage": "publish_failed",
                    "media_id": media_id,
                    "error": publish_result.get('errmsg')
                }
        else:
            print(f"\n{'='*60}")
            print(f"✅ 已保存到草稿箱！")
            print(f"   Media ID: {media_id}")
            if preview_to:
                print(f"   预览已发送到：{preview_to}")
            print(f"   请登录公众号后台查看草稿")
            print(f"{'='*60}")
            
            return {
                "success": True,
                "stage": "draft_saved",
                "media_id": media_id,
                "draft_result": draft_result
            }


def main():
    """命令行入口"""
    import argparse
    
    parser = argparse.ArgumentParser(description='微信公众号文章发布工具')
    parser.add_argument('--title', '-t', required=True, help='文章标题')
    parser.add_argument('--author', '-a', default='OpenClaw', help='作者')
    parser.add_argument('--digest', '-d', help='摘要')
    parser.add_argument('--content', '-c', help='Markdown 内容文件路径')
    parser.add_argument('--images', '-i', nargs='+', help='图片文件路径')
    parser.add_argument('--cover', help='封面图路径（默认使用第一张图片）')
    parser.add_argument('--preview', '-p', help='预览微信号')
    parser.add_argument('--publish', action='store_true', help='自动群发')
    parser.add_argument('--output', '-o', help='输出结果 JSON 文件')
    
    args = parser.parse_args()
    
    # 读取内容文件
    if args.content:
        with open(args.content, 'r', encoding='utf-8') as f:
            content = f.read()
    else:
        print("❌ 请提供内容文件 (--content)")
        sys.exit(1)
    
    # 创建发布器
    publisher = WechatPublisher()
    
    # 执行发布流程
    result = publisher.publish_full(
        title=args.title,
        author=args.author,
        digest=args.digest or args.title[:50],
        markdown_content=content,
        image_paths=args.images,
        cover_image_path=args.cover,
        preview_to=args.preview,
        auto_publish=args.publish
    )
    
    # 输出结果
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(f"\n📄 结果已保存到：{args.output}")
    
    sys.exit(0 if result.get('success') else 1)


if __name__ == "__main__":
    main()