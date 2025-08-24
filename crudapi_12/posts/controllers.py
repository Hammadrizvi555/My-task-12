from django.http import JsonResponse
from django.core.exceptions import ValidationError, ObjectDoesNotExist
from .validators import BlogPostValidator
from .services import BlogPostService

class BlogPostController:
    @staticmethod
    def create_post(request):
        """Handle POST /posts"""
        try:
            # Parse and validate JSON data
            data = BlogPostValidator.parse_json_body(request)
            validated_data = BlogPostValidator.validate_post_data(data)
            
            # Create post
            post = BlogPostService.create_post(validated_data)
            
            return JsonResponse({
                'message': 'Post created successfully',
                'data': BlogPostService.post_to_dict(post)
            }, status=201)
            
        except ValidationError as e:
            return JsonResponse({
                'error': str(e) if isinstance(e.messages, str) else e.messages
            }, status=400)
        except Exception as e:
            return JsonResponse({
                'error': 'Internal server error'
            }, status=500)
    
    @staticmethod
    def get_all_posts(request):
        """Handle GET /posts"""
        try:
            # Validate pagination parameters
            page, per_page = BlogPostValidator.validate_pagination_params(request)
            
            # Get posts with pagination
            posts, total = BlogPostService.get_all_posts(page, per_page)
            
            return JsonResponse({
                'data': BlogPostService.posts_to_dict(posts),
                'pagination': {
                    'page': page,
                    'per_page': per_page,
                    'total': total,
                    'total_pages': (total + per_page - 1) // per_page
                }
            }, status=200)
            
        except ValidationError as e:
            return JsonResponse({
                'error': str(e)
            }, status=400)
        except Exception as e:
            return JsonResponse({
                'error': 'Internal server error'
            }, status=500)
    
    @staticmethod
    def get_post(request, post_id):
        """Handle GET /posts/:id"""
        try:
            post = BlogPostService.get_post_by_id(post_id)
            return JsonResponse({
                'data': BlogPostService.post_to_dict(post)
            }, status=200)
            
        except ObjectDoesNotExist:
            return JsonResponse({
                'error': f'Post with ID {post_id} not found'
            }, status=404)
        except Exception as e:
            return JsonResponse({
                'error': 'Internal server error'
            }, status=500)
    
    @staticmethod
    def update_post(request, post_id):
        """Handle PUT /posts/:id"""
        try:
            # Check if post exists
            post = BlogPostService.get_post_by_id(post_id)
            
            # Parse and validate data
            data = BlogPostValidator.parse_json_body(request)
            validated_data = BlogPostValidator.validate_post_data(data)
            
            # Update post
            updated_post = BlogPostService.update_post(post, validated_data)
            
            return JsonResponse({
                'message': 'Post updated successfully',
                'data': BlogPostService.post_to_dict(updated_post)
            }, status=200)
            
        except ObjectDoesNotExist:
            return JsonResponse({
                'error': f'Post with ID {post_id} not found'
            }, status=404)
        except ValidationError as e:
            return JsonResponse({
                'error': str(e) if isinstance(e.messages, str) else e.messages
            }, status=400)
        except Exception as e:
            return JsonResponse({
                'error': 'Internal server error'
            }, status=500)
    
    @staticmethod
    def delete_post(request, post_id):
        """Handle DELETE /posts/:id"""
        try:
            post = BlogPostService.get_post_by_id(post_id)
            deleted_id = BlogPostService.delete_post(post)
            
            return JsonResponse({
                'message': f'Post with ID {deleted_id} deleted successfully'
            }, status=200)
            
        except ObjectDoesNotExist:
            return JsonResponse({
                'error': f'Post with ID {post_id} not found'
            }, status=404)
        except Exception as e:
            return JsonResponse({
                'error': 'Internal server error'
            }, status=500)