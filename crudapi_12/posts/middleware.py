class ContentTypeMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        # Check for JSON content type for POST/PUT requests
        if request.method in ['POST', 'PUT']:
            content_type = request.META.get('CONTENT_TYPE', '')
            if 'application/json' not in content_type:
                from django.http import JsonResponse
                return JsonResponse({
                    'error': 'Content-Type must be application/json'
                }, status=400)
        
        response = self.get_response(request)
        return response