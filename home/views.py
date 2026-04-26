from django.shortcuts import render, redirect
import requests
from dotenv import load_dotenv
import os

load_dotenv()

BITLY_ACCESS_TOKEN = os.getenv('BITLY_ACCESS_TOKEN')

def index(request):
    return render(request, 'index.html')


def index_form(request):
    if request.method == 'POST':
        long_url = request.POST.get('long_url')

        # Safety check
        if not long_url:
            return render(request, 'new_url.html', {
                'shortened_url': 'ERROR: No URL provided'
            })

        shortened_url = shorten_url(long_url)

        return render(request, 'new_url.html', {
            'shortened_url': shortened_url
        })

    return redirect('index')


def shorten_url(long_url):
    url = 'https://api-ssl.bitly.com/v4/shorten'

    headers = {
        'Authorization': f'Bearer {BITLY_ACCESS_TOKEN}',
        'Content-Type': 'application/json'
    }

    data = {
        'long_url': long_url
    }

    try:
        response = requests.post(url, headers=headers, json=data)

        # DEBUG (optional)
        print("STATUS:", response.status_code)
        print("RESPONSE:", response.text)

        # Bitly usually returns 200 or 201
        if response.status_code in [200, 201]:
            return response.json().get('link', 'ERROR: No link in response')
        else:
            return f"ERROR: {response.status_code} - {response.text}"

    except Exception as e:
        return f"ERROR: {str(e)}"