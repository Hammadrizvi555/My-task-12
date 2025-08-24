from django.core.exceptions import ObjectDoesNotExist
from .models import BlogPost

class BlogPostService:
    @staticmethod
    def create_post(validated_data):
        """Create a new blog post"""
        try:
            return BlogPost.objects.create(**validated_data)
        except Exception as e:
            raise Exception(f"Error creating post: {str(e)}")
    
    @staticmethod
    def get_all_posts(page=1, per_page=10):
        """Get all posts with pagination"""
        try:
            start = (page - 1) * per_page
            end = start + per_page
            posts = BlogPost.objects.all()[start:end]
            total = BlogPost.objects.count()
            return posts, total
        except Exception as e:
            raise Exception(f"Error retrieving posts: {str(e)}")
    
    @staticmethod
    def get_post_by_id(post_id):
        """Get single post by ID"""
        try:
            return BlogPost.objects.get(id=post_id)
        except ObjectDoesNotExist:
            raise ObjectDoesNotExist(f"Post with ID {post_id} not found")
        except Exception as e:
            raise Exception(f"Error retrieving post: {str(e)}")
    
    @staticmethod
    def update_post(post, validated_data):
        """Update existing post"""
        try:
            for field, value in validated_data.items():
                setattr(post, field, value)
            post.save()
            return post
        except Exception as e:
            raise Exception(f"Error updating post: {str(e)}")
    
    @staticmethod
    def delete_post(post):
        """Delete post"""
        try:
            post_id = post.id
            post.delete()
            return post_id
        except Exception as e:
            raise Exception(f"Error deleting post: {str(e)}")
    
    @staticmethod
    def post_to_dict(post):
        """Convert post object to dictionary"""
        return {
            'id': post.id,
            'title': post.title,
            'content': post.content,
            'author': post.author,
            'created_at': post.created_at.isoformat(),
            'updated_at': post.updated_at.isoformat()
        }
    
    @staticmethod
    def posts_to_dict(posts):
        """Convert queryset to list of dictionaries"""
        return [BlogPostService.post_to_dict(post) for post in posts]