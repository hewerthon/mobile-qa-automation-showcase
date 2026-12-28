from urllib.request import urlopen
import ssl
from bs4 import BeautifulSoup


nif_filter = ''
url1 = "http://testdata.examplebank.example/nif"
with urlopen(url1) as html_doc1:
    text_html1 = html_doc1.read()
    #print(text_html1)
    soup1 = BeautifulSoup(text_html1, "html.parser")
    print(soup1)
    for nifs in soup1.select("#nif"):
        nif_filter = nifs.text.strip()
        print(nif_filter)

