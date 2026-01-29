from django.shortcuts import render

def chat_view(request):
    user_input = ""
    response = ""

    if request.method == "POST":
        user_input = request.POST.get("message")

        data = {
               # EYES
           "kajal": "Long-lasting Kajal | ₹199",
           "eyeliner": " Waterproof Eyeliner | ₹249",
           "mascara": "Volume Mascara | ₹399",
           "eye shadow": " Eye Shadow Palette | ₹699",
           "eyebrow": " Eyebrow Pencil | ₹199",
           "lipstick": " Matte, Glossy Lipsticks | ₹299",
           "liquid lipstick": " Liquid Lipstick | ₹399",
           "lip balm": " Lip Balm | ₹149",
           "lip gloss": " Lip Gloss | ₹249",
            # MEN
           "beard oil": "Beard Oil for men | ₹349",
           "after shave": " After Shave Lotion | ₹299",
             # FACE
      
  "face wash": " Face Wash for oily, dry & sensitive skin | ₹199 - ₹399",
  "face scrub": " Face Scrub for oily & normal skin (removes dead skin) | ₹249",
  "face cream": " Face Cream for dry & normal skin (glowing skin) | ₹299",
  "moisturizer": " Moisturizer for all skin types | ₹349",
  "toner": " Toner for oily & combination skin (tightens pores) | ₹299",
  "serum": " Face Serum for dry, dull & aging skin (skin repair) | ₹499",
  "sunscreen": " SPF 30 & 50 Sunscreen for all skin types | ₹399",
  "foundation": " Foundation for all skin types & shades | ₹599",
  "compact": "Compact Powder for oily & combination skin | ₹299",
  "primer": "Primer for oily & normal skin (smooth makeup base) | ₹499",
  "blush": "Blush for all skin types (natural look) | ₹349",




     "hi":"Hello I can help with skincare and makeup advice.",
     "lipstick": " Matte lipsticks last longer.",
     "skincare": " Cleanse, moisturize, and use sunscreen daily.",
     "foundation": " Choose foundation based on your skin type."
        }

        response = data.get(
            user_input.lower(),
            "I'm CosmoBot Ask me anything about beauty!"
        )

    return render(request, "chatbot/chat.html", {
        "user_input": user_input,
        "response": response
    })
