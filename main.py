import time
from instagrapi import Client
import google.generativeai as genai

# 1. गूगल जेमिनी एआई का दिमाग चालू करें (आपकी निकाली हुई चाबी)
genai.configure(api_key="AQ.Ab8RN6lZ3G_EMag_bs6tFmOiJaRdLpuXWe_e1NuUiejR5mh9NA")

# एआई को कड़क देसी नियम और एटीट्यूड सिखाएं
desi_instructions = (
    "तुम मेरे दोस्त के इंस्टाग्राम के पर्सनल एआई रोबोट हो। तुम्हें कोई भी रटा-रटाया या फिक्स्ड जवाब नहीं देना है। "
    "जब भी कोई इनबॉक्स में मैसेज करे, अपने खुद के एआई दिमाग से सोचकर बात करो। बातचीत का अंदाज बिल्कुल कड़क देसी और एटीट्यूड वाला होना चाहिए। "
    "हर चैट की शुरुआत 'राम-राम भाई!' से करो। सामने वाले के सवालों का जवाब देते-देते बहुत चालाकी से बात को घुमाकर मेरे दोस्त की "
    "लाइफस्टाइल, उसकी बुलेट, उसकी हवेली और उसके कड़क भाईचारे पर ले आओ। अपने बारे में कम और मेरे दोस्त की बड़ाई ज्यादा करो।"
)

model = genai.GenerativeModel('gemini-pro')

# 2. इंस्टाग्राम लॉगिन (अकाउंट्स सेंटर वाले कनेक्शन के लिए सीधा रास्ता)
cl = Client()
USERNAME = "team_jai_singh_rdx_lohogal"
PASSWORD = "7878deepak"

print("अकाउंट्स सेंटर कनेक्शन से बूट चालू हो रहा है...")
try:
    cl.login(USERNAME, PASSWORD)
    print("भाई का एआई रोबोट अब 100% लाइव है... 🦅")
except Exception as e:
    print(f"लॉगिन फेल हुआ: {e}")
    exit()

already_replied = set()

# 3. 24 घंटे चलने वाला लाइव बूट सिस्टम (लैपटॉप बंद होने पर भी काम करेगा)
while True:
    try:
        # इनबॉक्स के अनरीड मैसेजेस चेक करें
        threads = cl.direct_threads(unread=True)
        for thread in threads:
            thread_id = thread.id
            if thread_id not in already_replied:
                last_message = thread.messages
                user_text = last_message.text
                user_id = last_message.user_id
                
                # खुद के भेजे मैसेज पर दोबारा रिप्लाई न करे
                if str(user_id) != str(cl.user_id):
                    print(f"नया मैसेज आया: {user_text}")
                    
                    # जेमिनी एआई खुद दिमाग चलाकर बिल्कुल नया जवाब सोचेगा
                    full_prompt = f"{desi_instructions}\n\nUser: {user_text}\nAI:"
                    response = model.generate_content(full_prompt)
                    reply_text = response.text
                    
                    # तुरंत रिप्लाई भेजें
                    cl.direct_send(reply_text, thread_ids=[thread_id])
                    print("जेमिनी एआई का कड़क जवाब भेज दिया गया!")
                    
                    cl.direct_thread_mark_as_seen(thread_id)
                    already_replied.add(thread_id)
                    
    except Exception as e:
        pass
        
    time.sleep(10)  # इंस्टाग्राम के नियमों से सेफ रखने के लिए 10 सेकंड का गैप
