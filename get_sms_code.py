
from bs4 import BeautifulSoup
from urllib.request import urlopen

'''URL = "https://verification.examplebank.example/Sms"
html_doc = urlopen(URL).read()
soup = BeautifulSoup(html_doc, "html.parser")
for dataBox in soup.select("tr:nth-child(1) td:nth-child(2)"):
    content = dataBox.text
    print(content.strip())'''


'''def get_sms():
    code = ""
    URL = "https://verification.examplebank.example/Sms"
    with urlopen(URL) as html_doc:
        text_html = html_doc.read()
        #print(text_html)
        soup = BeautifulSoup(text_html, "html.parser")
        for sms in soup.select("tr:nth-child(1) td:nth-child(2)"):
            code = sms.text.strip()
            #print(code)
    return code

code = get_sms()
print(code)'''


def get_iban():
    iban_code = ""
    URL = "http://testdata.examplebank.example/iban/"
    with urlopen(URL) as html_doc:
        text_html = html_doc.read()
        print(text_html)
        soup = BeautifulSoup(text_html, "html.parser")
        for iban in soup.select("#iban"):
            iban_code = iban.text.strip()
            print(iban_code)
    return iban_code

iban_number = get_iban()

print(iban_number)