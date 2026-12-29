from imdb_collection import Cinemagoer
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT


ia = Cinemagoer()


# -----------------------------
# IMDb IDs (Top Rated Lists)
# -----------------------------

movies_ids = [
    "0111161", # Shawshank Redemption
    "0068646", # Godfather
    "0468569", # Dark Knight
    "0071562",
    "0050083",
    "0108052"
]


series_ids = [
    "0903747", # Breaking Bad
    "0944947", # Game of Thrones
    "7366338", # Chernobyl
    "1475582"
]


# NOTE:
# Extend automatically by using IMDb datasets
# instead of writing IDs manually



# -----------------------------
# Fetch IMDb Data
# -----------------------------

def get_details(ids):

    result = []

    for movie_id in ids:

        try:

            data = ia.get_movie(movie_id)


            title = data.get("title","Unknown")

            year = data.get("year","")

            rating = data.get("rating","N/A")


            cast = data.get("cast",[])

            characters = ", ".join(
                [
                    str(actor)
                    for actor in cast[:3]
                ]
            )


            plot = data.get("plot",
                    ["Plot not available"])


            plot = plot[0].split("::")[0]


            result.append(
                {
                "title":f"{title} ({year})",
                "rating":str(rating),
                "characters":characters,
                "plot":plot
                }
            )


            print("Collected:",title)


        except Exception as e:

            print(e)



    return result



movies = get_details(movies_ids)

series = get_details(series_ids)



# -----------------------------
# Create Word Document
# -----------------------------

doc = Document()


section = doc.sections[0]

section.top_margin = Inches(.5)
section.bottom_margin = Inches(.5)



title = doc.add_heading(
    "IMDb Top Movies & TV Series",
    level=1
)

title.alignment = WD_ALIGN_PARAGRAPH.CENTER



def create_table(name,data):

    doc.add_heading(name,level=1)


    table = doc.add_table(
        rows=1,
        cols=5
    )

    table.style="Table Grid"

    table.alignment=WD_TABLE_ALIGNMENT.CENTER



    headers=[
        "Rank",
        "Title",
        "IMDb Rating",
        "Leading Characters",
        "Plot"
    ]


    for i,h in enumerate(headers):

        cell=table.rows[0].cells[i]

        cell.text=h

        cell.paragraphs[0].runs[0].bold=True



    for i,item in enumerate(data,1):

        row=table.add_row().cells


        row[0].text=str(i)

        row[1].text=item["title"]

        row[2].text="⭐ "+item["rating"]

        row[3].text=item["characters"]

        row[4].text=item["plot"]



create_table(
    "Top IMDb Movies",
    movies
)


create_table(
    "Top IMDb Series",
    series
)



doc.save(
    "IMDb_Collection.docx"
)


print("DOCX Created Successfully!")