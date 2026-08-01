import re
def extraction(url):
    features=[]
    features.append(len(url))
    features.append(1 if "https" in url else 0)
    features.append(url.count("."))
    features.append(1 if '@' in url else 0)
    features.append(1 if "-" in url else 0)  
    features.append(sum(c.isdigit() for c in url))
    ip=r'\d+\.\d+\.\d+\.\d+'
    features.append(1 if re.search(ip,url) else 0)
    return features