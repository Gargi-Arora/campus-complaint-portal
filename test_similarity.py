from complaints.ml import get_embedder, util

pairs = [
    ("Scholarship money has not come yet", "scholarship amount not received yet"),
    ("Wifi not working in hostel", "hostel me net nahi chal raha"),
    ("Wifi not working in hostel", "Water not coming in hostel"),
    ("Mess food is cold", "Projector not working in class"),
]

for a, b in pairs:
    va, vb = get_embedder().encode([a, b])
    print(round(float(util.cos_sim(va, vb)), 2), "|", a, "|", b)