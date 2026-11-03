import json
import os

db_path = r"c:\Users\admin\Desktop\Dakhil 2027\dakhil_study_guide_db.json"
with open(db_path, "r", encoding="utf-8") as f:
    db = json.load(f)

html = """
<h2>দাখিল ২০২৭ পরীক্ষার্থীদের জন্য স্পেশাল স্টাডি গাইড ও সাজেশন (Dakhil 2027 Study Guide & Suggestion)</h2>

<p>بِسْمِ اللَّهِ الرَّحْمَنِ الرَّحِيم<br>
আসসালামু আলাইকুম ওয়া রাহমাতুল্লাহ।</p>

<p>বাংলাদেশ মাদরাসা শিক্ষা বোর্ডের দাখিল ২০২৭ (Dakhil 2027) ব্যাচের শিক্ষার্থীদের জন্য <strong>Abswer.com</strong> নিয়ে এসেছে এক অভাবনীয় উপহার! দাখিল পরীক্ষার প্রস্তুতিকে আরও সহজ, গোছানো ও নিখুঁত করতে আমরা শেয়ার করছি সকল বিষয়ের—কুরআন, হাদিস, আরবি, ফিকহ থেকে শুরু করে সাধারণ বিষয়গুলোর এক্সক্লুসিভ স্টাডি ম্যাটেরিয়াল।</p>

<h3>📚 What We Are Offering (আমরা কী দিচ্ছি?)</h3>
<p>পরীক্ষায় শতভাগ প্রস্তুতির জন্য আমাদের এই স্পেশাল স্টাডি গাইডে তোমরা পাবে:</p>
<ul>
    <li><strong>পাঠ্যবই (Textbooks):</strong> প্রতিটি বিষয়ের মূল বইয়ের সম্পূর্ণ ডিজিটাল ভার্সন।</li>
    <li><strong>বহুনির্বাচনি প্রশ্ন (MCQ):</strong> পরীক্ষায় কমন পড়ার মতো সবচেয়ে গুরুত্বপূর্ণ MCQ গুলো।</li>
    <li><strong>প্রশ্নপত্র সাজেশন (Suggestions):</strong> সৃজনশীল, রচনামূলক ও সংক্ষিপ্ত প্রশ্নের ১০০% কার্যকরী সাজেশন।</li>
    <li><strong>উত্তরমালা (Answers):</strong> প্রতিটি সাজেশন ও প্রশ্নের নির্ভুল সমাধান।</li>
    <li><strong>বোর্ড প্রশ্ন ও মডেল টেস্ট (Board Questions):</strong> বিগত সালের প্রশ্ন ও নিজেদের যাচাই করার জন্য স্পেশাল মডেল টেস্ট।</li>
</ul>

<h3>📖 Read Online for Free (সম্পূর্ণ ফ্রি-তে অনলাইনে পড়ার সুবিধা)</h3>
<p>তোমাদের সুবিধার্থে আমরা সবগুলো ফাইল সাবজেক্ট অনুযায়ী সাজিয়ে রেখেছি। তোমরা চাইলে নিচের পিডিএফ আইকনে ক্লিক করে প্রতিটি বিষয়ের ফাইল সরাসরি অনলাইনে পড়তে পারবে।</p>

<p>⚠️ <strong>গুরুত্বপূর্ণ সতর্কতা:</strong> ওয়েবসাইট থেকে সরাসরি কোনো PDF ফাইল ডাউনলোড করার অপশন বা সুবিধা নেই। এখান থেকে তোমরা শুধুমাত্র অনলাইনে ফাইলগুলো পড়তে পারবে।</p>

"""

import gdown

print("Fetching Google Drive file IDs...")
gdrive_url = "https://drive.google.com/drive/folders/1PthRkApGHfuyz_oDU4cTKf4GTq4iy5Q0?usp=sharing"
gdrive_files = gdown.download_folder(gdrive_url, skip_download=True, quiet=True)
filename_to_drive_id = {}
for gf in gdrive_files:
    name_only = os.path.basename(gf.path)
    filename_to_drive_id[name_only] = gf.id

subjects = db.get("subjects", {})

# Sort subjects by sub_id
sorted_subjects = sorted(subjects.values(), key=lambda x: int(x["sub_id"]))

for sub in sorted_subjects:
    sub_name = sub["sub_name"]
    sub_title = sub.get("sub_title", "")
    chapters = sub["chapters"]
    
    html += f"<h4>{sub_name} ({sub_title})</h4>\n"
    html += "<!-- PDF Download Table -->\n"
    html += "<table>\n"
    html += "<thead>\n"
    html += "<tr>\n"
    html += '<th style="text-align:center; width:12%"> SL </th>\n'
    html += '<th style="text-align:left; width:70%"> বিষয় ও বিবরণ </th>\n'
    html += '<th style="text-align:center; width:18%"> PDF </th>\n'
    html += "</tr>\n"
    html += "</thead>\n"
    html += "<tbody>\n"
    
    sl = 1
    for chap_id, chap in chapters.items():
        chapter_name = chap["chapter_name"]
        filename = chap.get("file_name", chap_id + ".pdf") # Ensure we get the filename
        
        drive_id = filename_to_drive_id.get(filename)
        if drive_id:
            blob_url = f"https://drive.google.com/file/d/{drive_id}/view?usp=sharing"
        else:
            chapter_url = chap["chapter_url"]
            blob_url = chapter_url.replace("raw.githubusercontent.com", "github.com").replace("/main/", "/blob/main/")
        
        sl_str = f"{sl:02d}"
        
        html += f'<tr><td style="text-align:center">{sl_str}</td><td>{chapter_name}</td><td style="text-align:center">\n'
        html += f'  <a href="{blob_url}" target="_blank" rel="noopener noreferrer"><i class="fas fa-file-pdf-o" style="font-size:36px;color:var(--linkC)"></i></a></td></tr>\n'
        sl += 1
        
    html += "</tbody>\n"
    html += "</table>\n<br>\n"

html += """
<h3>📥 Want to Download PDFs? (পিডিএফগুলো ডাউনলোড করতে চাও?)</h3>
<p>তোমরা যদি পিডিএফগুলো নিজেদের ফোনে সেভ করে অফলাইনে পড়তে চাও এবং কোনো রকম ইন্টারনেট ছাড়াই যেকোনো সময় প্রস্তুতি নিতে চাও, তবে আজই আমাদের অফিসিয়াল অ্যান্ড্রয়েড অ্যাপ <strong>"দাখিল ২০২৭: Dakhil Study Guide"</strong> ইনস্টল করে নাও!</p>

<p><strong>অ্যাপে যে যে প্রিমিয়াম সুবিধাগুলো পাবে:</strong><br>
✅ এক ক্লিকে যেকোনো বিষয়ের PDF অফলাইন ডাউনলোড সুবিধা।<br>
✅ দ্রুত গতির ও ইউজার ফ্রেন্ডলি চমৎকার ইন্টারফেস।<br>
✅ বিষয়ভিত্তিক সুন্দর ক্যাটাগরি ও কুইক নেভিগেশন।<br>
✅ কোনো রকম ঝামেলা ছাড়া পড়াশোনার সেরা অভিজ্ঞতা।</p>

<p>👇 <strong>App Download Link (প্লে-স্টোর থেকে ডাউনলোড করুন):</strong><br>
📲 <a href="https://play.google.com/store/apps/details?id=com.abswer.dakhil" target="_blank" rel="noopener noreferrer"><strong>Download Dakhil Study Guide 2027 App from Play Store</strong></a></p>

<p>وَقُلْ رَبِّ زِدْنِي عِلْمًا <em>(হে আমার রব, আমার জ্ঞান বৃদ্ধি করে দিন)</em>।<br>
সবাইকে দাখিল ২০২৭ পরীক্ষার জন্য আন্তরিক শুভকামনা। তোমাদের প্রস্তুতি হোক সেরা! নিয়মিত নতুন সব আপডেট পেতে <strong>Abswer.com</strong> এর সাথেই থাকো।</p>
"""

out_path = r"C:\Users\admin\.gemini\antigravity\brain\76e0a243-2d77-44bf-be06-65850a2c455d\abswer_wordpress_html_post.md"
with open(out_path, "w", encoding="utf-8") as f:
    f.write(html)

print(f"HTML artifact generated at {out_path}")
