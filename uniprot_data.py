import requests


def search_uniprot(disease_name):

    url = "https://rest.uniprot.org/uniprotkb/search"

    params = {
        "query": f'"{disease_name}"',
        "format": "json",
        "size": 5
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=20
        )

        response.raise_for_status()

        data = response.json()

        proteins = []

        for entry in data.get("results", []):

            proteins.append({
                "Protein Name": entry.get(
                    "proteinDescription", {}
                ).get(
                    "recommendedName", {}
                ).get(
                    "fullName", {}
                ).get(
                    "value", "Name unavailable"
                ),

                "Gene": ", ".join(
                    gene.get("geneName", {}).get("value", "")
                    for gene in entry.get("genes", [])
                ),

                "Accession": entry.get("primaryAccession", ""),

                "Organism": entry.get(
                    "organism", {}
                ).get("scientificName", "Unknown")
            })

        return proteins

    except requests.RequestException as error:
        print("UniProt Error:", error)
        return []

    except (KeyError, TypeError, ValueError) as error:
        print("Data Error:", error)
        return []