from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .controllers import BlogPostController

@csrf_exempt
@require_http_methods(["POST"])
def create_post(request):
    return BlogPostController.create_post(request)

@require_http_methods(["GET"])
def get_all_posts(request):
    return BlogPostController.get_all_posts(request)

@require_http_methods(["GET"])
def get_post(request, post_id):
    return BlogPostController.get_post(request, post_id)

@csrf_exempt
@require_http_methods(["PUT"])
def update_post(request, post_id):
    return BlogPostController.update_post(request, post_id)

@csrf_exempt
@require_http_methods(["DELETE"])
def delete_post(request, post_id):
    return BlogPostController.delete_post(request, post_id)