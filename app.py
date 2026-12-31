
import streamlit as st

from disease_data import disease_database
from ncbi_data import search_ncbi
from uniprot_data import search_uniprot
from medlineplus_data import search_medlineplus


st.set_page_config(
    page_title="BioIntel",
    page_icon="🧬",
    layout="wide"
)

st.title("🧬 BioIntel")

st.write(
    "Your Biomedical Information and Research Platform"
)

st.write(
    "Explore disease information, symptoms, treatments, "
    "research papers, genes and proteins."
)

st.divider()

disease = st.text_input("Enter Disease Name")


if st.button("Search"):

    disease_name = disease.strip()

    if not disease_name:

        st.warning("Please enter a disease name.")

    else:

        st.header(f"Results for {disease_name.title()}")

        # MEDLINEPLUS INFORMATION

        st.subheader("1. 🏥 Disease Information from MedlinePlus")

        with st.spinner("Searching MedlinePlus..."):

            health_results = search_medlineplus(disease_name)

        if health_results:

            st.success(
                f"{len(health_results)} health topics found!"
            )

            for index, result in enumerate(health_results, start=1):

                st.markdown(
                    f"### {index}. {result['Title']}"
                )

                st.write(result["Summary"])

                if result["Source"]:

                    st.markdown(
                        f"[Read More on MedlinePlus]"
                        f"({result['Source']})"
                    )

                st.divider()

        else:

            st.info(
                "No MedlinePlus health topics found for this search."
            )

        # LOCAL DATABASE INFORMATION

        if disease_name.lower() in disease_database:

            st.subheader("Additional Local Information")

            data = disease_database[disease_name.lower()]

            st.markdown("### Overview")
            st.write(data["Overview"])

            st.markdown("### Symptoms")

            for symptom in data["Symptoms"]:
                st.write(f"• {symptom}")

            st.markdown("### Treatment")

            for treatment in data["Treatment"]:
                st.write(f"• {treatment}")

        st.divider()

        # PUBMED INFORMATION

        st.subheader("2. 📚 Research Papers from PubMed")

        with st.spinner("Searching PubMed..."):

            papers = search_ncbi(disease_name)

        if papers:

            st.success(f"{len(papers)} papers found!")

            for index, paper in enumerate(papers, start=1):

                st.markdown(
                    f"### {index}. {paper['Title']}"
                )

                st.write("Publication Date:", paper["Date"])
                st.write("Journal:", paper["Journal"])

                pubmed_id = paper["PubMed ID"]

                st.markdown(
                    f"[Read Research Paper]"
                    f"(https://pubmed.ncbi.nlm.nih.gov/{pubmed_id}/)"
                )

                st.divider()

        else:

            st.warning("No research papers found.")

        # UNIPROT INFORMATION

        st.subheader("3. 🧪 Protein Information from UniProt")

        with st.spinner("Searching UniProt..."):

            proteins = search_uniprot(disease_name)

        if proteins:

            st.success(f"{len(proteins)} protein records found!")

            for index, protein in enumerate(proteins, start=1):

                st.markdown(f"### Protein {index}")

                st.write(
                    "**Protein Name:**",
                    protein["Protein Name"]
                )

                st.write(
                    "**Gene:**",
                    protein["Gene"]
                )

                st.write(
                    "**Organism:**",
                    protein["Organism"]
                )

                accession = protein["Accession"]

                st.markdown(
                    f"[View Protein on UniProt]"
                    f"(https://www.uniprot.org/uniprotkb/{accession}/entry)"
                )

                st.divider()

        else:

            st.warning("No protein records found.")

        st.caption(
            "BioIntel is an educational research platform. "
            "Information should be verified using the linked sources."
        )