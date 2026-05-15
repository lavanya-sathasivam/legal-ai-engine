import json
import os
import re

def clean_text(text):
    text=re.sub(r"\s+"," ",text)
    return text.strip()

def process_sections(file_path,law_name):
    with open(file_path,"r",encoding="utf-8") as f:
        data=json.load(f)
    docs=[]
    for section in data:
        sec_num=section.get("section_number","")
        title=section.get("title","")
        chapter=section.get("chapter","")
        clauses=section.get("clauses",[])
        clause_text=""
        for clause in clauses:
            clause_text+=clause.get("text","")+" "
        clause_text=clean_text(clause_text)
        doc={
            "LAW": law_name,
            "SECTION": sec_num,
            "TITLE": title,
            "CHAPTER": chapter,
            "TEXT": clause_text
        }
        docs.append(doc)
    return docs

def process_constitution(file_path):
    with open(file_path,"r",encoding="utf-8") as f:
        data=json.load(f)
    docs=[]
    articles=data.get("articles",[])
    for article in articles:
        art_num=article.get("article_number","")
        head=article.get("heading","")
        part=article.get("part","")
        text=""
        clauses=article.get("clauses",[])
        for clause in clauses:
            text+=clause.get("text","")+" "
            children=clause.get("children",[])
            for child in children:
                text+=child.get("text","")+" "
        text=clean_text(text)
        doc={
            "LAW": "Constitution of India",
            "ARTICLE": art_num,
            "PART": part,
            "TITLE": head,
            "TEXT": text
        }
        docs.append(doc)
    return docs

def main():
    base_path=os.path.dirname(os.path.abspath(__file__))
    datasets_path=os.path.join(base_path,"..","datasets")
    output_path=os.path.join(base_path,"..","processed_laws")
    os.makedirs(output_path,exist_ok=True)

    bns_docs=process_sections(os.path.join(datasets_path,"corrected_bns.json"),"BNS 2023")
    bnss_docs=process_sections(os.path.join(datasets_path,"corrected_bnss.json"),"BNSS 2023")
    bsa_docs=process_sections(os.path.join(datasets_path,"corrected_bsa.json"),"BSA 2023")
    constitution_docs=process_constitution(os.path.join(datasets_path,"constitution_en.json"))

    all_docs=bns_docs+bnss_docs+bsa_docs+constitution_docs

    output_file=os.path.join(output_path,"legal_docs.json")
    with open(output_file,"w",encoding="utf-8") as f:
        json.dump(all_docs,f,indent=2,ensure_ascii=False)

    print(f"Processed {len(all_docs)} legal documents and saved to {output_file}")
    
if __name__=="__main__":
    main()