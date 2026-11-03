import os
import json

base_dir = r"c:\Users\admin\Desktop\Dakhil 2027"

subject_mapping = {
    "01. Quran": {"sub_id": "101", "sub_name": "কুরআন মজিদ ও তাজভিদ"},
    "02. Hadith": {"sub_id": "102", "sub_name": "হাদিস শরিফ"},
    "03. Arabic 1st": {"sub_id": "103", "sub_name": "আরবি প্রথম পত্র"},
    "04. Arabic 2nd": {"sub_id": "104", "sub_name": "আরবি দ্বিতীয় পত্র"},
    "05. Fiqh": {"sub_id": "133", "sub_name": "আকাইদ ও ফিকহ"},
    "06. Bangla 1st": {"sub_id": "134", "sub_name": "বাংলা প্রথম পত্র"},
    "07. Bangla 2nd": {"sub_id": "135", "sub_name": "বাংলা দ্বিতীয় পত্র"},
    "08. English 1st": {"sub_id": "136", "sub_name": "ইংরেজি প্রথম পত্র"},
    "09. English 2nd": {"sub_id": "137", "sub_name": "ইংরেজি দ্বিতীয় পত্র"},
    "10. Math": {"sub_id": "108", "sub_name": "গণিত"},
    "11. History": {"sub_id": "109", "sub_name": "ইসলামের ইতিহাস"},
    "12. ICT": {"sub_id": "140", "sub_name": "তথ্য ও যোগাযোগ প্রযুক্তি"},
    "13. Physics": {"sub_id": "130", "sub_name": "পদার্থবিজ্ঞান"},
    "14. Chemistry": {"sub_id": "131", "sub_name": "রসায়ন"},
    "15. Biology": {"sub_id": "132", "sub_name": "জীববিজ্ঞান"},
    "16. Higher Math": {"sub_id": "115", "sub_name": "উচ্চতর গণিত"},
    "17. BGS": {"sub_id": "143", "sub_name": "বাংলাদেশ ও বিশ্বপরিচয়"},
    "18. Civics": {"sub_id": "111", "sub_name": "পৌরনীতি ও নাগরিকতা"},
    "19. Matiq": {"sub_id": "112", "sub_name": "মানতিক"},
    "20. Agriculture": {"sub_id": "113", "sub_name": "কৃষিশিক্ষা"},
    "21. Home Science": {"sub_id": "114", "sub_name": "গার্হস্থ্য বিজ্ঞান"}
}

def get_chapter_type(filename, sub_info):
    name = filename.lower()
    sub_id = int(sub_info["sub_id"])
    sub_name = sub_info["sub_name"]
    
    if 'textbook' in name:
        return 1, f"{sub_name} পাঠ্যবই"
    elif 'mcq' in name:
        return 2, "বহুনির্বাচনি প্রশ্ন"
    elif 'saqs' in name:
        return 3, "প্রশ্নপত্র সাজেশন"
    elif 'cq' in name and 'mcq' not in name:
        return 3, "প্রশ্নপত্র সাজেশন"
    elif 'question' in name and 'board' not in name:
        return 3, "প্রশ্নপত্র সাজেশন"
    elif 'answers' in name:
        return 4, "উত্তরমালা"
    elif 'board' in name:
        return 5, "বোর্ড প্রশ্ন ও মডেল টেস্ট"
    else:
        return 6, "অন্যান্য"

subtitle_mapping = {
    "101": "Quran Mazid and Tajbid",
    "102": "Hadith Sharif",
    "103": "Arabic First Paper",
    "104": "Arabic Second Paper",
    "133": "Akaid and Fiqh",
    "134": "Bangla First Paper",
    "135": "Bangla Second Paper",
    "136": "English First Paper",
    "137": "English Second Paper",
    "108": "General Mathematics",
    "109": "Islamic History",
    "140": "Information and Communication Technology (ICT)",
    "130": "Physics",
    "131": "Chemistry",
    "132": "Biology",
    "115": "Higher Mathematics",
    "143": "Bangladesh and Global Studies (BGS)",
    "111": "Civics and Citizenship",
    "112": "Mantiq (Logic)",
    "113": "Agriculture Studies",
    "114": "Home Science"
}

database = {"subjects": {}}

for folder_name, sub_info in subject_mapping.items():
    folder_path = os.path.join(base_dir, folder_name)
    if not os.path.exists(folder_path):
        continue
    
    files = [f for f in os.listdir(folder_path) if f.lower().endswith('.pdf')]
    
    chapters = []
    for f in files:
        order, chapter_name = get_chapter_type(f, sub_info)
        import urllib.parse
        encoded_folder = urllib.parse.quote(folder_name)
        encoded_f = urllib.parse.quote(f)
        chapter_url = f"https://raw.githubusercontent.com/madrashabd/Dakhil/main/{encoded_folder}/{encoded_f}"
        
        chapters.append({
            "filename": f,
            "order": order,
            "chapter_name": chapter_name,
            "chapter_url": chapter_url
        })
    
    # Sort chapters by order
    chapters.sort(key=lambda x: (x['order'], x['filename']))
    
    # Create the chapter list with IDs
    chapter_dict = {}
    for chap in chapters:
        # User requested chapter_id to be the pdf file name
        # We replace '.' with '_' because Firebase Realtime DB keys cannot contain '.'
        chap_id = chap['filename'].replace('.pdf', '')
        chapter_dict[chap_id] = {
            "chapter_id": chap_id,
            "chapter_name": chap['chapter_name'],
            "chapter_url": chap['chapter_url']
        }
        
    sub_id = sub_info["sub_id"]
    sub_title = subtitle_mapping.get(sub_id, folder_name)
    
    database["subjects"][sub_id] = {
        "sub_id": sub_id,
        "sub_name": sub_info["sub_name"],
        "sub_title": sub_title,
        "chapters": chapter_dict
    }

output_path = os.path.join(base_dir, "dakhil_study_guide_db.json")
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(database, f, ensure_ascii=False, indent=2)

print(f"JSON database generated at {output_path}")
