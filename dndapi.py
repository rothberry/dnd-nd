from ipdb import set_trace
from py_term_helpers import *
import requests

URL = "https://www.dnd5eapi.co/api/2014/"

response = requests.request("GET", URL)

top_wrap('DnD API')
print(response.text)
