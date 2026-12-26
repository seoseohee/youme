<div align="center">

<img src="assets/logo.png" width="190" alt="YOUME">

# YOUME (味)

**Tell it which ramen you like. It finds your next one.**

A one-minute survey turns your taste into numbers, and YOUME finds the products whose ingredients taste closest to you.

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![FlavorGraph](https://img.shields.io/badge/FlavorGraph-300--D_taste_vectors-FE9600)
![AWS](https://img.shields.io/badge/AWS-Lambda_+_Bedrock-20314E)
![Solar](https://img.shields.io/badge/LLM-Upstage_Solar-6C5CE7)

[한국어 README](README.ko.md)

<img src="assets/demo.gif" width="860" alt="Pick ramen you know, rate them, set your tastes, see your taste hexagon, get five matches, review one in the chat, and the list changes">

<sub>味 means "taste". Product photos are replaced with a drawing here.</sub>

</div>

---

## In Short

Most shops recommend what other people bought. YOUME starts from **what the food is made of**.

It reads the ingredient label, turns every ingredient into a taste vector, and compares that with yours. So two people looking at the same 351 products get different lists:

<img src="assets/two_tastes.png" width="900" alt="A person who likes hot food gets Garlic Yeul Ramen, Buldak and Shin Ramyun. A person who likes sweet and sour gets two bibim noodles and jjolmyeon">

<sub>Real output of the recommender for two made-up people. The number is the similarity, where 1 is a perfect match.</sub>

## How It Works

<img src="assets/how_it_works.png" width="900" alt="Ramen ingredients become the ramen's taste vector, the survey becomes your taste vector, the two are compared, and reviews move your vector">

1. **Products.** Ingredient labels are matched to [FlavorGraph](https://github.com/lamypark/FlavorGraph), which describes 8,298 ingredients and flavor compounds with 300 numbers each. A product is the average of its ingredients.
2. **You.** You rate ramen you know and set ten tastes, such as chili heat, black pepper, nuttiness and sourness. An LLM matches each taste to an ingredient in FlavorGraph. Half of your vector comes from the ramen, half from the tastes.
3. **Match.** Cosine similarity picks the five closest products.
4. **Learn.** Write a review in the chat. If you liked it, your vector moves 30% of the way toward that product. If not, it moves the same amount away.

There is also a **challenge mode** with less familiar ramen, and pressing "interested" sends a Slack message.

## Run It

You need Python 3.10 or newer and an [Upstage](https://console.upstage.ai) API key.

```bash
git clone https://github.com/seoseohee/youme.git
cd youme
pip install torch --index-url https://download.pytorch.org/whl/cpu   # CPU build, smaller
pip install -r requirements.txt
```

Put your key in `api_keys.json` in the project folder. Git ignores this file.

```json
{
  "SOLAR_API_KEY": "your key",
  "SOLAR_ENDPOINT": "https://api.upstage.ai/v1"
}
```

Then start the app from the project folder:

```bash
streamlit run streamlit/app.py
```

The first start downloads two language models, so it takes a while.

| Optional | How |
|---|---|
| Slack messages | Set the `SLACK_WEBHOOK_URL` environment variable to your own webhook. Without it, nothing is sent |
| Chat | Runs on the team's AWS Lambda and Bedrock. To use your own, change `API_ENDPOINT_URL` in `streamlit/chatbot.py` |

## Files

```text
├── streamlit/                # the app
│   ├── app.py                #   start here: loads models and the menu
│   ├── home.py  survey.py    #   welcome page and survey
│   ├── recommend.py          #   top five
│   ├── chatbot.py            #   reviews and chat
│   └── slackbot.py           #   Slack message
├── user_vector_generator.py  # survey -> your taste vector
├── recommend_products.py     # taste vector -> closest products
├── update_user_vector.py     # review -> updated vector
├── taste_hex_map.py          # taste hexagon
├── vector_visual.py          # 2-D map of all products and you
├── utils/                    # FlavorGraph loader, LLM calls, product crawler
└── data/                     # FlavorGraph, products and a sample user
```

The product list has 166 ramen from Market Kurly and 185 ready meals from Amazon.

## Good to Know

- **Scores are close together.** In our runs the top products sat between 0.88 and 0.93, so read the order as a hint. A mild eater can still be shown a very hot ramen.
- **Challenge mode is a demo.** It shows five products prepared in advance, the same for everyone.
- **Two survey items don't count yet.** *Buldak (Original)* and *Neoguri (Spicy)* have different names in the product list, so rating them does not change your vector.
- **One user at a time.** Everyone is saved as `user_1`.
- **How the pictures were made.** The app's own code ran without API keys. A fixed word list stood in for the LLM and a simple rule for the chat, so real results can differ a little.

## Team

Made by a team of four at a hackathon in November 2025. Team repository: [smct-hackathon-2025/Matsongi](https://github.com/smct-hackathon-2025/Matsongi).
