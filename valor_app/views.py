import subprocess
from django.http import JsonResponse


def scrape_url(request):
    url = request.GET.get('url')
    if url:
        # Execute Docker container with Selenium script
        command = ['docker', 'run', '-e', f'URL={url}', 'selenium-scrape', 'python', 'scrapper.py', '{url}']
        result = subprocess.run(command, capture_output=True)
        html_content = result.stdout.decode('utf-8')
        return JsonResponse({'html_content': html_content})
    else:
        return JsonResponse({'error': 'URL parameter is missing'}), 400

