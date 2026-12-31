
import requests
import xml.etree.ElementTree as ET
import re


def clean_html(text):
    """Remove HTML tags and clean text."""
    text = re.sub(r"<[^>]+>", " ", text)
    return " ".join(text.split())


def search_medlineplus(disease_name):
    url = "https://wsearch.nlm.nih.gov/ws/query"

    params = {
        "db": "healthTopics",
        "term": disease_name,
        "retmax": 5,
        "rettype": "brief"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=20
        )

        response.raise_for_status()

        root = ET.fromstring(response.content)

        results = []

        for document in root.findall(".//document"):

            title = ""
            summary = ""

            for content in document.findall("content"):

                name = content.attrib.get("name", "")

                if name == "title":
                    title = clean_html(
                        "".join(content.itertext())
                    )

                elif name == "FullSummary":
                    summary = clean_html(
                        "".join(content.itertext())
                    )

                elif name == "snippet" and not summary:
                    summary = clean_html(
                        "".join(content.itertext())
                    )

            results.append({
                "Title": title,
                "Summary": summary,
                "Source": document.attrib.get("url", "")
            })

        return results

    except requests.RequestException as error:
        print("MedlinePlus API Error:", error)
        return []

    except ET.ParseError as error:
        print("XML Parsing Error:", error)
        return []