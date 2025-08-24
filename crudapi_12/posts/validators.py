import json
from django.utils.html import strip_tags
from django.core.exceptions import ValidationError

class BlogPostValidator:
    @staticmethod
    def validate_post_data(data):
        """Validate and sanitize blog post data"""
        if not data:
            raise ValidationError("No data provided")
        
        # Sanitize input
        title = strip_tags(data.get('title', '')).strip()
        content = strip_tags(data.get('content', '')).strip()
        author = strip_tags(data.get('author', '')).strip()
        
        errors = {}
        
        if not title:
            errors['title'] = 'Title is required'
        elif len(title) > 200:
            errors['title'] = 'Title must be less than 200 characters'
        
        if not content:
            errors['content'] = 'Content is required'
        
        if not author:
            errors['author'] = 'Author is required'
        elif len(author) > 100:
            errors['author'] = 'Author name must be less than 100 characters'
        
        if errors:
            raise ValidationError(errors)
        
        return {
            'title': title,
            'content': content,
            'author': author
        }
    
    @staticmethod
    def parse_json_body(request):
        """Parse JSON body from request"""
        try:
            return json.loads(request.body)
        except json.JSONDecodeError:
            raise ValidationError("Invalid JSON format")
    
    @staticmethod
    def validate_pagination_params(request):
        """Validate pagination parameters"""
        page = request.GET.get('page', '1')
        per_page = request.GET.get('per_page', '10')
        
        try:
            page = int(page)
            per_page = int(per_page)
            
            if page < 1:
                raise ValidationError("Page must be a positive integer")
            if per_page < 1:
                raise ValidationError("Per page must be a positive integer")
            if per_page > 100:
                raise ValidationError("Per page cannot exceed 100")
                
            return page, per_page
        except ValueError:
            raise ValidationError("Page and per_page must be integers")