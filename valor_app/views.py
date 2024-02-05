from flask import Flask, request, jsonify
import subprocess
import docker

app = Flask(__name__)

@app.route('/scrape', methods=['GET'])
def scrape_url(request):
    url = request.GET.get('url')
    if url:
        # Execute Docker container with Selenium script
        command = ['docker', 'run', '-e', f'URL={url}', 'selenium-scrape']
        result = subprocess.run(command, capture_output=True)
        html_content = result.stdout.decode('utf-8')
        return jsonify({'html_content': html_content})
    else:
        return jsonify({'error': 'URL parameter is missing'}), 400

if __name__ == '__main__':
    app.run(debug=True)