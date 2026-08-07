from utility.model_utils import *
from blog.models import *

def blog_get_obj(pk):
    dictfield = dict(pk=pk)
    return model_get_obj(Blog, dictfield)

def blog_get_publish_objs():
    dictfield = dict(to_publish=True)
    return model_get_filter_objs(dictfield, objs=None, Model=Blog)

def blog_get_all_objs():
    return model_get_all_objs(Blog)

def blog_get_attachments_by_theme(blog_obj):
    res_theme = {}
    pattachment_objs = blog_get_all_attachments(blog_obj)
    if pattachment_objs:
        for obj in pattachment_objs:
            theme_key = obj.theme if obj.theme else THEME_NONE
            res_theme.setdefault(theme_key, [])
            res_theme[theme_key].append(obj)
    else:
        res_theme = {THEME_NONE: []}
    return res_theme

def blog_get_all_attachments(blog_obj):
    dictfield = dict(blog=blog_obj)
    return model_get_filter_objs(dictfield, Model=BlogAttachment)

def blog_get_all_attachments_pair():
    blog_objs = blog_get_publish_objs()
    return { obj: blog_get_attachments_by_theme(obj) for obj in blog_objs }

def blogitem_get_objs_by_blog(blog_obj):
    dictfield = dict(blog=blog_obj)
    return model_get_filter_objs(dictfield, Model=BlogItem).order_by('order')
