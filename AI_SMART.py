import tkinter as tk
import pyttsx3
import webbrowser
import urllib.parse
from PIL import Image, ImageTk
import tempfile, os

# ML
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# ------------------------
# CONTACTS
# ------------------------
CONTACTS = {
    "Mom": "919876543210",
    "Dad": "919876543211",
    "Doctor": "919876543212"
}

current_mode = "normal"

# ------------------------
# ML MODEL
# ------------------------
texts = [
    "call mom", "message mom", "send to mom",
    "call dad", "message dad",
    "doctor help", "call doctor",
    "emergency help", "urgent help"
]

labels = [
    "Mom","Mom","Mom",
    "Dad","Dad",
    "Doctor","Doctor",
    "Emergency","Emergency"
]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

model = MultinomialNB()
model.fit(X, labels)

def predict_intent(text):
    X_test = vectorizer.transform([text])
    return model.predict(X_test)[0]

# ------------------------
# AI COMMAND (UPDATED)
# ------------------------
def ai_command(text):
    intent = predict_intent(text.lower())

    global current_mode

    if intent == "Emergency":
        current_mode = "emergency"
        main_frame.pack_forget()
        contact_frame.pack()
        output_label.config(text="AI Suggestion: Emergency")
    elif intent in CONTACTS:
        current_mode = "normal"
        main_frame.pack_forget()
        contact_frame.pack()
        output_label.config(text=f"AI Suggestion: {intent}")

# ------------------------
# TEXT TO SPEECH
# ------------------------
try:
    engine = pyttsx3.init()
except:
    engine = None

def speak(text):
    if engine:
        try:
            engine.say(text)
            engine.runAndWait()
        except:
            pass

# ------------------------
# LOCATION (GPS)
# ------------------------
def get_location_link():
    html = """
    <html><script>
    navigator.geolocation.getCurrentPosition(
    function(pos){
        var lat = pos.coords.latitude;
        var lon = pos.coords.longitude;
        window.location.href="https://www.google.com/maps?q="+lat+","+lon;
    });
    </script></html>
    """

    f = tempfile.NamedTemporaryFile(delete=False, suffix=".html")
    f.write(html.encode())
    f.close()

    webbrowser.open("file://" + os.path.abspath(f.name))

# ------------------------
# WHATSAPP
# ------------------------
def send_whatsapp(msg, num):
    encoded = urllib.parse.quote(msg)
    webbrowser.open(f"https://wa.me/{num}?text={encoded}")

# ------------------------
# SEND MESSAGE
# ------------------------
def send_to_contact(name):
    number = CONTACTS[name]

    if current_mode == "emergency":
        speak("Sending emergency")
        get_location_link()
        message = "🚨 EMERGENCY! Help me!"
    else:
        speak("Sending message")
        message = "Hi"

    send_whatsapp(message, number)
    output_label.config(text=f"Sent to {name}")

# ------------------------
# UI SWITCH
# ------------------------
def open_contacts(mode):
    global current_mode
    current_mode = mode
    main_frame.pack_forget()
    contact_frame.pack()

def go_back():
    contact_frame.pack_forget()
    main_frame.pack()

# ------------------------
# UI
# ------------------------
root = tk.Tk()
root.title("AI Elder Assistant")
root.geometry("400x600")
root.configure(bg="white")

ICON_SIZE = (40,40)

try:
    img = Image.open(r"c:\Users\ALOK\Desktop\code.py\whatsapp.png.jpg").resize(ICON_SIZE)
    icon = ImageTk.PhotoImage(img)
except:
    icon = None

# MAIN FRAME
main_frame = tk.Frame(root, bg="white")

tk.Label(main_frame, text="AI Smart Helper",
         font=("Arial",20,"bold"), bg="white").pack(pady=20)

output_label = tk.Label(main_frame, text="", font=("Arial",14), bg="white")
output_label.pack(pady=20)

tk.Button(main_frame, text="🚨 EMERGENCY",
          font=("Arial",18,"bold"),
          bg="red", fg="white",
          width=20, height=2,
          command=lambda: open_contacts("emergency")).pack(pady=15)

tk.Button(main_frame, text=" WhatsApp",
          image=icon, compound="left",
          font=("Arial",16,"bold"),
          bg="#25D366", fg="white",
          width=220, height=60,
          command=lambda: open_contacts("normal")).pack(pady=15)

# AI INPUT
entry = tk.Entry(main_frame, font=("Arial",14))
entry.pack(pady=10)

tk.Button(main_frame, text="🤖 AI Command",
          command=lambda: ai_command(entry.get())).pack()

main_frame.pack()

# CONTACT FRAME
contact_frame = tk.Frame(root, bg="white")

tk.Label(contact_frame, text="Select Contact",
         font=("Arial",18,"bold"), bg="white").pack(pady=20)

for name in CONTACTS:
    tk.Button(contact_frame,
              text=f" {name}",
              image=icon,
              compound="left",
              font=("Arial",16,"bold"),
              bg="#25D366",
              fg="white",
              width=220,
              height=60,
              command=lambda n=name: send_to_contact(n)).pack(pady=10)

tk.Button(contact_frame, text="⬅️ Back",
          command=go_back).pack(pady=20)

root.mainloop()