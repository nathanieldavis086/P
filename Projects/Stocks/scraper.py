from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from datetime import date
import os
#import tkinter, n stuff like that

class Scraper:

    urls = {
    'NHMD': 'https://www.google.com/search?q=nhmd&oq=nhmd&gs_lcrp=EgZjaHJvbWUqBggAEEUYOzIGCAAQRRg7MgYIARBFGDsyBwgCEAAYgAQyDwgDEC4YChivARjHARiABDIJCAQQABgKGIAEMgcIBRAAGIAEMgcIBhAAGIAEMgcIBxAAGIAEMgwICBAAGAoYsQMYgAQyDAgJEAAYChixAxiABNIBCDEwNTBqMGo3qAIAsAIA&sourceid=chrome&ie=UTF-8&safe=active&ssui=on',
    'GEVO': 'https://www.google.com/search?q=gevo+stock&oq=gevo+st&gs_lcrp=EgZjaHJvbWUqEAgAEAAYgwEY4wIYsQMYgAQyEAgAEAAYgwEY4wIYsQMYgAQyEwgBEC4YgwEYxwEYsQMY0QMYgAQyDQgCEAAYgwEYsQMYgAQyBggDEEUYOTIHCAQQABiABDIHCAUQABiABDIHCAYQABiABDIHCAcQABiABDIHCAgQABiABDIHCAkQABiABKgCAbACAQ&sourceid=chrome&ie=UTF-8&safe=active&ssui=on',
    'T':  'https://www.google.com/search?q=t+stock&sca_esv=2d68b74fb50c3936&sca_upv=1&ei=mBuHZoCjBrO9kPIP_pKdWA&ved=0ahUKEwiAz7amsY6HAxWzHkQIHX5JBwsQ4dUDCBA&uact=5&oq=t+stock&gs_lp=Egxnd3Mtd2l6LXNlcnAiB3Qgc3RvY2syBhAAGAcYHjIGEAAYBxgeMgYQABgHGB4yBhAAGAcYHjIGEAAYBxgeMgcQABiABBgKMgYQABgHGB4yBxAAGIAEGAoyDRAuGIAEGNEDGMcBGAoyBxAAGIAEGApIjQxQpAZY3QtwAngBkAEAmAFhoAGlAaoBATK4AQPIAQD4AQGYAgOgAnDCAgoQABiwAxjWBBhHwgINEAAYgAQYsAMYQxiKBZgDAIgGAZAGCpIHAzIuMaAH0A4&sclient=gws-wiz-serp&safe=active&ssui=on',
    'PARA': 'https://www.google.com/search?q=paramount+stock&sca_esv=2d68b74fb50c3936&sca_upv=1&ei=uhuHZqGaHbWBt7UPzrCqwAE&ved=0ahUKEwih3-i2sY6HAxW1wK0AHU6YChgQ4dUDCBA&uact=5&oq=paramount+stock&gs_lp=Egxnd3Mtd2l6LXNlcnAiD3BhcmFtb3VudCBzdG9jazILEAAYgAQYsQMYgwEyCBAAGIAEGLEDMgsQABiABBiRAhiKBTIFEAAYgAQyCBAAGIAEGLEDMgUQABiABDIFEAAYgAQyBRAAGIAEMgUQABiABDIGEAAYBxgeSNkkUIkEWKAfcAF4AZABAJgBbKABxwWqAQM5LjG4AQPIAQD4AQGYAgugAvwFwgIKEAAYsAMY1gQYR8ICDRAAGIAEGLADGEMYigXCAg0QABiABBixAxhDGIoFwgIKEAAYgAQYQxiKBcICDBAuGNEDGAcYxwEYHsICEBAAGIAEGLEDGEMYgwEYigXCAg0QABiABBixAxiDARgNwgIHEAAYgAQYDcICChAAGIAEGLEDGA3CAhEQABiABBiRAhixAxiDARiKBcICDhAAGIAEGJECGLEDGIoFmAMAiAYBkAYKkgcEMTAuMaAH5j4&sclient=gws-wiz-serp&safe=active&ssui=on',
    'BLKB': 'https://www.google.com/search?q=blackbaud+stock&sca_esv=2d68b74fb50c3936&sca_upv=1&ei=7BuHZpOYHdvBuvQPq8CBgA4&ved=0ahUKEwiTvtTOsY6HAxXboI4IHStgAOAQ4dUDCBA&uact=5&oq=blackbaud+stock&gs_lp=Egxnd3Mtd2l6LXNlcnAiD2JsYWNrYmF1ZCBzdG9jazIGEAAYBxgeMgYQABgHGB4yBhAAGAcYHjIGEAAYBxgeMgYQABgHGB4yBhAAGAcYHjIGEAAYBxgeMgcQABiABBgKMgcQABiABBgKMgcQABiABBgKSPcVULgDWMcVcAJ4AZABAJgBbqAB-wWqAQM5LjG4AQPIAQD4AQGYAgmgArMEwgIKEAAYsAMY1gQYR8ICDRAAGIAEGLADGEMYigXCAg4QABiwAxjkAhjWBNgBAcICExAuGIAEGLADGEMYyAMYigXYAQLCAgoQABiABBhDGIoFwgINEAAYgAQYsQMYQxiKBcICFhAuGIAEGLEDGNEDGEMYgwEYxwEYigXCAhEQLhiABBixAxjHARiOBRivAcICDhAuGIAEGLEDGNEDGMcBwgIFEAAYgATCAiAQLhiABBixAxjHARiOBRivARiXBRjcBBjeBBjgBNgBA8ICEBAuGIAEGMcBGA0YjgUYrwHCAg8QLhiABBjRAxjHARgKGA3CAgcQABiABBgNwgIfEC4YgAQYxwEYDRiOBRivARiXBRjcBBjeBBjgBNgBA8ICChAAGIAEGLEDGA2YAwCIBgGQBhG6BgYIARABGAm6BgYIAhABGAi6BgYIAxABGBSSBwE5oAelSA&sclient=gws-wiz-serp&safe=active&ssui=on',
    'FSKAX': 'https://www.google.com/search?q=fskax+price&oq=fskax+price&gs_lcrp=EgZjaHJvbWUyCQgAEEUYORiABDIHCAEQABiABDIHCAIQABiABDIHCAMQABiABDIICAQQABgWGB4yCAgFEAAYFhgeMg0IBhAAGIYDGIAEGIoFMg0IBxAAGIYDGIAEGIoFMgoICBAAGIAEGKIEMgoICRAAGIAEGKIEqAIIsAIB&sourceid=chrome&ie=UTF-8&safe=active&ssui=on',
    'KR': 'https://www.google.com/search?q=kroger+stock&oq=kroger+stock&gs_lcrp=EgZjaHJvbWUyDwgAEEUYORiDARixAxiABDIHCAEQABiABDIHCAIQABiABDIHCAMQABiABDIHCAQQABiABDIHCAUQABiABDIHCAYQABiABDIHCAcQABiABDIHCAgQABiABDIHCAkQABiPAqgCBLACAQ&sourceid=chrome&ie=UTF-8&safe=active&ssui=on',
    'UPWK': 'https://www.google.com/search?q=upwork+stock&oq=upwork+sto&gs_lcrp=EgZjaHJvbWUqCggAEAAYsQMYgAQyCggAEAAYsQMYgAQyBggBEEUYOTIHCAIQABiABDIHCAMQABiABDIHCAQQABiABDIGCAUQRRg8MgYIBhBFGDwyBggHEEUYPKgCCLACAQ&sourceid=chrome&ie=UTF-8&safe=active&ssui=on',
    'TSLA': 'https://www.google.com/search?q=tesla+stock&sca_esv=4bb6b1564136f20c&sca_upv=1&ei=KXKEZoqFO8fQkPIPp9eVwAQ&ved=0ahUKEwjKvYO4p4mHAxVHKEQIHadrBUgQ4dUDCA8&uact=5&oq=tesla+stock&gs_lp=Egxnd3Mtd2l6LXNlcnAiC3Rlc2xhIHN0b2NrMhUQABiABBixAxhDGIMBGIoFGEYY-gEyEBAAGIAEGLEDGEMYgwEYigUyERAAGIAEGJECGLEDGIMBGIoFMhEQABiABBiRAhixAxiDARiKBTIREAAYgAQYkQIYsQMYgwEYigUyCxAAGIAEGLEDGIMBMgsQABiABBixAxiDATILEAAYgAQYsQMYgwEyCxAAGIAEGLEDGIMBMgsQABiABBixAxiDATIhEAAYgAQYsQMYQxiDARiKBRhGGPoBGJcFGIwFGN0E2AECSLETUP4FWJwScAJ4AZABAJgBeKABrASqAQM1LjK4AQPIAQD4AQGYAgigAo8EwgIKEAAYsAMY1gQYR8ICDRAAGIAEGLADGEMYigXCAhcQLhiABBiRAhixAxjRAxiDARjHARiKBcICDRAAGIAEGLEDGEMYigXCAggQABiABBixA8ICBhAAGAcYHsICJhAuGIAEGJECGLEDGNEDGIMBGMcBGIoFGJcFGNwEGN4EGOAE2AEBwgIHEAAYgAQYCsICDRAuGIAEGNEDGMcBGAqYAwCIBgGQBgq6BgYIARABGBS6BgYIAhABGBOSBwM2LjKgB-Ut&sclient=gws-wiz-serp&safe=active&ssui=on',
    'TTWO': 'https://www.google.com/search?q=ttwo+stock&oq=tt&gs_lcrp=EgZjaHJvbWUqBggAEEUYOzIGCAAQRRg7Mg0IARAuGIMBGLEDGIAEMgoIAhAuGLEDGIAEMgoIAxAuGLEDGIAEMgoIBBAAGLEDGIAEMhYIBRAuGIMBGK8BGMcBGLEDGIAEGIoFMgoIBhAAGLEDGIAEMgoIBxAAGLEDGIAEMg0ICBAAGIMBGLEDGIAEMgcICRAAGI8C0gEIMjkyNWowajmoAgiwAgE&sourceid=chrome&ie=UTF-8&safe=active&ssui=on',
    'SBUX': 'https://www.google.com/search?q=sbux+stock&oq=sbux+s&gs_lcrp=EgZjaHJvbWUqCggAEAAYsQMYgAQyCggAEAAYsQMYgAQyBggBEEUYOTIKCAIQABixAxiABDIKCAMQABixAxiABDIKCAQQABixAxiABDIHCAUQABiABDIHCAYQABiABDIGCAcQRRg8qAIIsAIB&sourceid=chrome&ie=UTF-8&safe=active&ssui=on',
    'FVRR': 'https://www.google.com/search?q=fiverr+stock&oq=fiverr+stock&gs_lcrp=EgZjaHJvbWUyDAgAEEUYORixAxiABDIHCAEQABiABDIHCAIQABiABDIHCAMQABiABDIHCAQQABiABDIHCAUQABiABDIHCAYQABiABDIHCAcQABiABDIHCAgQABiABDIHCAkQABiABKgCCLACAQ&sourceid=chrome&ie=UTF-8&safe=active&ssui=on',
    'FXAIX': 'https://www.google.com/search?q=fxaix+stock&oq=fxaix+st&gs_lcrp=EgZjaHJvbWUqDQgAEAAYgwEYsQMYgAQyDQgAEAAYgwEYsQMYgAQyDQgBEAAYgwEYsQMYgAQyBggCEEUYOTIHCAMQABiABDIHCAQQABiABDIHCAUQABiABDIHCAYQABiABDIGCAcQRRg8qAIIsAIB&sourceid=chrome&ie=UTF-8&safe=active&ssui=on'
    }



    #works no touch
    def initial_prices():
    #initial stuff
        file = open('Prices.txt', 'w') #overwrite here bc in the case that u want to start over it'll start over
        init_prices = '''
PRICES AT PURCHASE:

    NHMD: 0.00065

    GEVO: 0.89

    T: 16.89

    PARA: 12.66

    BLKB: 72.08

    FSKAX: 147.1

    KR: 45

    UPWK: 14.11

    TSLA: 174.91

    TTWO: 169.76

    SBUX: 80.47

    FVRR: 28.02
        
    FXAIX: 186.32


            '''
        file.write(init_prices)



    def lesketit():


        #urls
        urls = {
    'NHMD': 'https://www.google.com/search?q=nhmd&oq=nhmd&gs_lcrp=EgZjaHJvbWUqBggAEEUYOzIGCAAQRRg7MgYIARBFGDsyBwgCEAAYgAQyDwgDEC4YChivARjHARiABDIJCAQQABgKGIAEMgcIBRAAGIAEMgcIBhAAGIAEMgcIBxAAGIAEMgwICBAAGAoYsQMYgAQyDAgJEAAYChixAxiABNIBCDEwNTBqMGo3qAIAsAIA&sourceid=chrome&ie=UTF-8&safe=active&ssui=on',
    'GEVO': 'https://www.google.com/search?q=gevo+stock&oq=gevo+st&gs_lcrp=EgZjaHJvbWUqEAgAEAAYgwEY4wIYsQMYgAQyEAgAEAAYgwEY4wIYsQMYgAQyEwgBEC4YgwEYxwEYsQMY0QMYgAQyDQgCEAAYgwEYsQMYgAQyBggDEEUYOTIHCAQQABiABDIHCAUQABiABDIHCAYQABiABDIHCAcQABiABDIHCAgQABiABDIHCAkQABiABKgCAbACAQ&sourceid=chrome&ie=UTF-8&safe=active&ssui=on',
    'T':  'https://www.google.com/search?q=t+stock&sca_esv=2d68b74fb50c3936&sca_upv=1&ei=mBuHZoCjBrO9kPIP_pKdWA&ved=0ahUKEwiAz7amsY6HAxWzHkQIHX5JBwsQ4dUDCBA&uact=5&oq=t+stock&gs_lp=Egxnd3Mtd2l6LXNlcnAiB3Qgc3RvY2syBhAAGAcYHjIGEAAYBxgeMgYQABgHGB4yBhAAGAcYHjIGEAAYBxgeMgcQABiABBgKMgYQABgHGB4yBxAAGIAEGAoyDRAuGIAEGNEDGMcBGAoyBxAAGIAEGApIjQxQpAZY3QtwAngBkAEAmAFhoAGlAaoBATK4AQPIAQD4AQGYAgOgAnDCAgoQABiwAxjWBBhHwgINEAAYgAQYsAMYQxiKBZgDAIgGAZAGCpIHAzIuMaAH0A4&sclient=gws-wiz-serp&safe=active&ssui=on',
    'PARA': 'https://www.google.com/search?q=paramount+stock&sca_esv=2d68b74fb50c3936&sca_upv=1&ei=uhuHZqGaHbWBt7UPzrCqwAE&ved=0ahUKEwih3-i2sY6HAxW1wK0AHU6YChgQ4dUDCBA&uact=5&oq=paramount+stock&gs_lp=Egxnd3Mtd2l6LXNlcnAiD3BhcmFtb3VudCBzdG9jazILEAAYgAQYsQMYgwEyCBAAGIAEGLEDMgsQABiABBiRAhiKBTIFEAAYgAQyCBAAGIAEGLEDMgUQABiABDIFEAAYgAQyBRAAGIAEMgUQABiABDIGEAAYBxgeSNkkUIkEWKAfcAF4AZABAJgBbKABxwWqAQM5LjG4AQPIAQD4AQGYAgugAvwFwgIKEAAYsAMY1gQYR8ICDRAAGIAEGLADGEMYigXCAg0QABiABBixAxhDGIoFwgIKEAAYgAQYQxiKBcICDBAuGNEDGAcYxwEYHsICEBAAGIAEGLEDGEMYgwEYigXCAg0QABiABBixAxiDARgNwgIHEAAYgAQYDcICChAAGIAEGLEDGA3CAhEQABiABBiRAhixAxiDARiKBcICDhAAGIAEGJECGLEDGIoFmAMAiAYBkAYKkgcEMTAuMaAH5j4&sclient=gws-wiz-serp&safe=active&ssui=on',
    'BLKB': 'https://www.google.com/search?q=blackbaud+stock&sca_esv=2d68b74fb50c3936&sca_upv=1&ei=7BuHZpOYHdvBuvQPq8CBgA4&ved=0ahUKEwiTvtTOsY6HAxXboI4IHStgAOAQ4dUDCBA&uact=5&oq=blackbaud+stock&gs_lp=Egxnd3Mtd2l6LXNlcnAiD2JsYWNrYmF1ZCBzdG9jazIGEAAYBxgeMgYQABgHGB4yBhAAGAcYHjIGEAAYBxgeMgYQABgHGB4yBhAAGAcYHjIGEAAYBxgeMgcQABiABBgKMgcQABiABBgKMgcQABiABBgKSPcVULgDWMcVcAJ4AZABAJgBbqAB-wWqAQM5LjG4AQPIAQD4AQGYAgmgArMEwgIKEAAYsAMY1gQYR8ICDRAAGIAEGLADGEMYigXCAg4QABiwAxjkAhjWBNgBAcICExAuGIAEGLADGEMYyAMYigXYAQLCAgoQABiABBhDGIoFwgINEAAYgAQYsQMYQxiKBcICFhAuGIAEGLEDGNEDGEMYgwEYxwEYigXCAhEQLhiABBixAxjHARiOBRivAcICDhAuGIAEGLEDGNEDGMcBwgIFEAAYgATCAiAQLhiABBixAxjHARiOBRivARiXBRjcBBjeBBjgBNgBA8ICEBAuGIAEGMcBGA0YjgUYrwHCAg8QLhiABBjRAxjHARgKGA3CAgcQABiABBgNwgIfEC4YgAQYxwEYDRiOBRivARiXBRjcBBjeBBjgBNgBA8ICChAAGIAEGLEDGA2YAwCIBgGQBhG6BgYIARABGAm6BgYIAhABGAi6BgYIAxABGBSSBwE5oAelSA&sclient=gws-wiz-serp&safe=active&ssui=on',
    'FSKAX': 'https://www.google.com/search?q=fskax+price&oq=fskax+price&gs_lcrp=EgZjaHJvbWUyCQgAEEUYORiABDIHCAEQABiABDIHCAIQABiABDIHCAMQABiABDIICAQQABgWGB4yCAgFEAAYFhgeMg0IBhAAGIYDGIAEGIoFMg0IBxAAGIYDGIAEGIoFMgoICBAAGIAEGKIEMgoICRAAGIAEGKIEqAIIsAIB&sourceid=chrome&ie=UTF-8&safe=active&ssui=on',
    'KR': 'https://www.google.com/search?q=kroger+stock&oq=kroger+stock&gs_lcrp=EgZjaHJvbWUyDwgAEEUYORiDARixAxiABDIHCAEQABiABDIHCAIQABiABDIHCAMQABiABDIHCAQQABiABDIHCAUQABiABDIHCAYQABiABDIHCAcQABiABDIHCAgQABiABDIHCAkQABiPAqgCBLACAQ&sourceid=chrome&ie=UTF-8&safe=active&ssui=on',
    'UPWK': 'https://www.google.com/search?q=upwork+stock&oq=upwork+sto&gs_lcrp=EgZjaHJvbWUqCggAEAAYsQMYgAQyCggAEAAYsQMYgAQyBggBEEUYOTIHCAIQABiABDIHCAMQABiABDIHCAQQABiABDIGCAUQRRg8MgYIBhBFGDwyBggHEEUYPKgCCLACAQ&sourceid=chrome&ie=UTF-8&safe=active&ssui=on',
    'TSLA': 'https://www.google.com/search?q=tesla+stock&sca_esv=4bb6b1564136f20c&sca_upv=1&ei=KXKEZoqFO8fQkPIPp9eVwAQ&ved=0ahUKEwjKvYO4p4mHAxVHKEQIHadrBUgQ4dUDCA8&uact=5&oq=tesla+stock&gs_lp=Egxnd3Mtd2l6LXNlcnAiC3Rlc2xhIHN0b2NrMhUQABiABBixAxhDGIMBGIoFGEYY-gEyEBAAGIAEGLEDGEMYgwEYigUyERAAGIAEGJECGLEDGIMBGIoFMhEQABiABBiRAhixAxiDARiKBTIREAAYgAQYkQIYsQMYgwEYigUyCxAAGIAEGLEDGIMBMgsQABiABBixAxiDATILEAAYgAQYsQMYgwEyCxAAGIAEGLEDGIMBMgsQABiABBixAxiDATIhEAAYgAQYsQMYQxiDARiKBRhGGPoBGJcFGIwFGN0E2AECSLETUP4FWJwScAJ4AZABAJgBeKABrASqAQM1LjK4AQPIAQD4AQGYAgigAo8EwgIKEAAYsAMY1gQYR8ICDRAAGIAEGLADGEMYigXCAhcQLhiABBiRAhixAxjRAxiDARjHARiKBcICDRAAGIAEGLEDGEMYigXCAggQABiABBixA8ICBhAAGAcYHsICJhAuGIAEGJECGLEDGNEDGIMBGMcBGIoFGJcFGNwEGN4EGOAE2AEBwgIHEAAYgAQYCsICDRAuGIAEGNEDGMcBGAqYAwCIBgGQBgq6BgYIARABGBS6BgYIAhABGBOSBwM2LjKgB-Ut&sclient=gws-wiz-serp&safe=active&ssui=on',
    'TTWO': 'https://www.google.com/search?q=ttwo+stock&oq=tt&gs_lcrp=EgZjaHJvbWUqBggAEEUYOzIGCAAQRRg7Mg0IARAuGIMBGLEDGIAEMgoIAhAuGLEDGIAEMgoIAxAuGLEDGIAEMgoIBBAAGLEDGIAEMhYIBRAuGIMBGK8BGMcBGLEDGIAEGIoFMgoIBhAAGLEDGIAEMgoIBxAAGLEDGIAEMg0ICBAAGIMBGLEDGIAEMgcICRAAGI8C0gEIMjkyNWowajmoAgiwAgE&sourceid=chrome&ie=UTF-8&safe=active&ssui=on',
    'SBUX': 'https://www.google.com/search?q=sbux+stock&oq=sbux+s&gs_lcrp=EgZjaHJvbWUqCggAEAAYsQMYgAQyCggAEAAYsQMYgAQyBggBEEUYOTIKCAIQABixAxiABDIKCAMQABixAxiABDIKCAQQABixAxiABDIHCAUQABiABDIHCAYQABiABDIGCAcQRRg8qAIIsAIB&sourceid=chrome&ie=UTF-8&safe=active&ssui=on',
    'FVRR': 'https://www.google.com/search?q=fiverr+stock&oq=fiverr+stock&gs_lcrp=EgZjaHJvbWUyDAgAEEUYORixAxiABDIHCAEQABiABDIHCAIQABiABDIHCAMQABiABDIHCAQQABiABDIHCAUQABiABDIHCAYQABiABDIHCAcQABiABDIHCAgQABiABDIHCAkQABiABKgCCLACAQ&sourceid=chrome&ie=UTF-8&safe=active&ssui=on',
    'FXAIX': 'https://www.google.com/search?q=fxaix+stock&oq=fxaix+st&gs_lcrp=EgZjaHJvbWUqDQgAEAAYgwEYsQMYgAQyDQgAEAAYgwEYsQMYgAQyDQgBEAAYgwEYsQMYgAQyBggCEEUYOTIHCAMQABiABDIHCAQQABiABDIHCAUQABiABDIHCAYQABiABDIGCAcQRRg8qAIIsAIB&sourceid=chrome&ie=UTF-8&safe=active&ssui=on'
    }



        #setting headless mode(no GUI)
        options = Options()
        options.add_argument('--headless')

        #driving
        driver = webdriver.Chrome(options=options)
        date_today = date.today()
        date_time_string = f'''
Date: {date_today}'''
        file = open('Prices.txt', 'a')
        file.write(date_time_string)

        #loop thru urls, scrapes price, makes that into appendable string, and appends it to txt
        for element in urls:
            driver.get(urls[element])
            price = driver.find_element(By.CSS_SELECTOR, '#knowledge-finance-wholepage__entity-summary > div.aviV4d > g-card-section > div > g-card-section > div.wGt0Bc > div.PZPZlf > span:nth-child(1) > span > span.IsqQVc.NprOob.wT3VGc')
            real_price = price.text
            string_to_append = f'''
    {element}: {real_price}
    '''
            file = open('Prices.txt', 'a')
            file.write(string_to_append)


        #at very end
        driver.quit()


    def wipe():
        if os.path.exists('Prices.txt'):
            os.remove('Prices.txt')
        else:
            pass



scraper = Scraper
scraper.wipe()
#scraper.initial_prices()
#scraper.lesketit()