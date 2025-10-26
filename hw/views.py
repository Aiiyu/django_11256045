from django.shortcuts import render
from django.http import HttpResponse

def whoamI(request):
    return HttpResponse(
        f'''
<html>
<body>
<h1>台北商業大學五專資管科11256045陳柏宇</h1>
</body>
</html>
''')