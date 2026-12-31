from Bio import Entrez

# NCBI configuration
Entrez.email = "priyaashukla99@gmail.com"


def search_ncbi(disease_name):

    try:
        # Search disease-related research papers
        handle = Entrez.esearch(
            db="pubmed",
            term=f'"{disease_name}"[Title/Abstract]',
            retmax=5
        )

        result = Entrez.read(handle)
        handle.close()

        paper_ids = result["IdList"]

        if not paper_ids:
            return []

        # Fetch paper details
        handle = Entrez.esummary(
            db="pubmed",
            id=",".join(paper_ids)
        )

        summaries = Entrez.read(handle)
        handle.close()

        papers = []

        for paper in summaries:
            papers.append({
                "Title": paper.get("Title", "Title unavailable"),
                "Date": paper.get("PubDate", "Date unavailable"),
                "Journal": paper.get(
                    "FullJournalName", "Journal unavailable"
                ),
                "PubMed ID": paper.get("Id", "")
            })

        return papers

    except Exception as error:
        print("NCBI Error:", error)
        return []