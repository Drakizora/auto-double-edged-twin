# don't touch these
BREEZECLAN = 0
MARSHCLAN = 1
OUTSIDER = 2

# Set your clan to BREEZECLAN or MARSHCLAN to decide which clan is on the left or right
YOUR_CLAN = BREEZECLAN
# Set True if you want to use custom colors for character names or False if not
USE_CUSTOM_COLORS = False

# List of characters
clans = {
    "breezeclan_players": [
      "barkpaw",
      "poolpaw",
      "rainpaw",
      "rookpaw",
      "clawpaw",
      "peakpaw",
      "sweetpaw"
    ],
    "breezeclan_npcs": [
      "jaystar",
      "wheatstalk",
      "icestorm",
      "badgerstripe",
      "woolyfang",
      "pinewhisker",
      "raggedthroat",
      "appletuft",
      "foxtail",
      "mothlight",
      "kestrelfeather",
      "dovefrost",
      "heavyheart",
      "wheekpaw",
      "leafpaw",
      "batfoot",
      "ivorytree",
      "eaglecry"
    ],
    "marshclan_players": [
      "thornpaw",
      "stormpaw",
      "sunpaw",
      "snailpaw",
      "otterpaw",
      "lionpaw",
      "pearlpaw",
      "riverpaw"
    ],
    "marshclan_npcs": [
      "smokestar",
      "swiftsky",
      "cindercloud",
      "stagfang",
      "sharptooth",
      "nightwind",
      "heatherstorm",
      "rabbitskip",
      "mudface",
      "lightstep",
      "rosewing",
      "darkpool",
      "pebblepaw",
      "peachpaw",
      "brackensong",
      "sootnose",
      "berryspring"
    ],
    "outsider_npcs": [
      "poppet",
      "remy"
    ]
}

# Hex colors to be used for names of characters
# Only used if USE_CUSTOM_COLORS is True
colors = {
  "players": "#879CB9",
  "npcs": "#C3B27B"
}

# Image links to be used for the specified characters 
icons = {
  
  "barkpaw": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/e3a8d1a2-1956-4d58-ba27-829257a3fabc/dngtqo4-a64962ab-4cd8-48e7-82ba-738310c28474.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiIvZi9lM2E4ZDFhMi0xOTU2LTRkNTgtYmEyNy04MjkyNTdhM2ZhYmMvZG5ndHFvNC1hNjQ5NjJhYi00Y2Q4LTQ4ZTctODJiYS03MzgzMTBjMjg0NzQucG5nIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.K78bYF_oFgPLsWOnn_liyGeCtfBhbOaAP7IulwXI9rA",
  "poolpaw": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/e3a8d1a2-1956-4d58-ba27-829257a3fabc/dngtqli-ead75846-8320-4897-afb2-4c7781e20350.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiIvZi9lM2E4ZDFhMi0xOTU2LTRkNTgtYmEyNy04MjkyNTdhM2ZhYmMvZG5ndHFsaS1lYWQ3NTg0Ni04MzIwLTQ4OTctYWZiMi00Yzc3ODFlMjAzNTAucG5nIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.SPgzZqvwmQI1mizdLJdzSASSvYQAi9_iHdaIgjU8m-o",
  "rainpaw": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/e3a8d1a2-1956-4d58-ba27-829257a3fabc/dngtqmk-338e166a-7929-4efc-8600-e19bf7c74fc8.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiIvZi9lM2E4ZDFhMi0xOTU2LTRkNTgtYmEyNy04MjkyNTdhM2ZhYmMvZG5ndHFtay0zMzhlMTY2YS03OTI5LTRlZmMtODYwMC1lMTliZjdjNzRmYzgucG5nIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.VNtSaetScEJJ_oT9v14_D_fLFfFHIfdj9ux5qTD5W88",
  "rookpaw": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/e3a8d1a2-1956-4d58-ba27-829257a3fabc/dngtqlp-d3ab7f4b-8c3e-40db-875e-ca467d8c165b.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiIvZi9lM2E4ZDFhMi0xOTU2LTRkNTgtYmEyNy04MjkyNTdhM2ZhYmMvZG5ndHFscC1kM2FiN2Y0Yi04YzNlLTQwZGItODc1ZS1jYTQ2N2Q4YzE2NWIucG5nIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.EsWQfKdIbx1qCeKE4kHDKs0vj9xa_7pQSjS3APgb38g",
  "clawpaw": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/e3a8d1a2-1956-4d58-ba27-829257a3fabc/dngtqlv-a85a6169-28e8-4e8a-b328-933805446e48.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiIvZi9lM2E4ZDFhMi0xOTU2LTRkNTgtYmEyNy04MjkyNTdhM2ZhYmMvZG5ndHFsdi1hODVhNjE2OS0yOGU4LTRlOGEtYjMyOC05MzM4MDU0NDZlNDgucG5nIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.lHpgEwYQdV6fTjHCyIXPfbh7Xiawbu92Wn96-ayuSF4",
  "peakpaw": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/e3a8d1a2-1956-4d58-ba27-829257a3fabc/dngtqmd-a8741b32-cbaa-4532-bc14-e9ee2d713408.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiIvZi9lM2E4ZDFhMi0xOTU2LTRkNTgtYmEyNy04MjkyNTdhM2ZhYmMvZG5ndHFtZC1hODc0MWIzMi1jYmFhLTQ1MzItYmMxNC1lOWVlMmQ3MTM0MDgucG5nIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.mNjPmlTcskKK6xGt_ZAIQRk53ufGGDkOwJI2xxvuqcc",
  "sweetpaw": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/e3a8d1a2-1956-4d58-ba27-829257a3fabc/dngtqp6-fbcc83f4-c6c2-44e9-88ea-de0cff5fbf06.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiIvZi9lM2E4ZDFhMi0xOTU2LTRkNTgtYmEyNy04MjkyNTdhM2ZhYmMvZG5ndHFwNi1mYmNjODNmNC1jNmMyLTQ0ZTktODhlYS1kZTBjZmY1ZmJmMDYucG5nIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.-MK0hxZznc3mI7sO7jLpCwYV5NRgCbCYtMH5LIGxva0",
  
  "thornpaw": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/e3a8d1a2-1956-4d58-ba27-829257a3fabc/dngtqok-e83cfd53-ea54-4923-ad9b-c11837097892.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiIvZi9lM2E4ZDFhMi0xOTU2LTRkNTgtYmEyNy04MjkyNTdhM2ZhYmMvZG5ndHFvay1lODNjZmQ1My1lYTU0LTQ5MjMtYWQ5Yi1jMTE4MzcwOTc4OTIucG5nIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.FZCZohErwUPdTTMK7-t_Nvs_6YV0WCDvtIB-A4fCA44",
  "stormpaw": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/e3a8d1a2-1956-4d58-ba27-829257a3fabc/dngtqnm-9fb236b7-8711-48e4-8f04-5c837dd40d3d.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiIvZi9lM2E4ZDFhMi0xOTU2LTRkNTgtYmEyNy04MjkyNTdhM2ZhYmMvZG5ndHFubS05ZmIyMzZiNy04NzExLTQ4ZTQtOGYwNC01YzgzN2RkNDBkM2QucG5nIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.LPTNCNPf7NpJr_Vp3SpMG1W_CzwpyNUrrWJu5VMyiYs",
  "sunpaw": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/e3a8d1a2-1956-4d58-ba27-829257a3fabc/dngtqm4-653b32cc-b36b-4459-9b61-69f61c486537.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiIvZi9lM2E4ZDFhMi0xOTU2LTRkNTgtYmEyNy04MjkyNTdhM2ZhYmMvZG5ndHFtNC02NTNiMzJjYy1iMzZiLTQ0NTktOWI2MS02OWY2MWM0ODY1MzcucG5nIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.BDRAvuZIDIzZA0w3jk_ZoMjAuynn7dsw5w2mDYmVBg8",
  "snailpaw": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/e3a8d1a2-1956-4d58-ba27-829257a3fabc/dngtqks-fb92a455-38ff-4e06-988d-07db4d27b23f.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiIvZi9lM2E4ZDFhMi0xOTU2LTRkNTgtYmEyNy04MjkyNTdhM2ZhYmMvZG5ndHFrcy1mYjkyYTQ1NS0zOGZmLTRlMDYtOTg4ZC0wN2RiNGQyN2IyM2YucG5nIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.j8gQ7qXZdoidXa-igPlEoNuNtz-FOZ5KfSYmgaYaGZ8",
  "otterpaw": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/e3a8d1a2-1956-4d58-ba27-829257a3fabc/dngtqns-131b25c6-dfe9-48f9-92f8-2369d3440e24.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiIvZi9lM2E4ZDFhMi0xOTU2LTRkNTgtYmEyNy04MjkyNTdhM2ZhYmMvZG5ndHFucy0xMzFiMjVjNi1kZmU5LTQ4ZjktOTJmOC0yMzY5ZDM0NDBlMjQucG5nIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.rilFatrTe8QX_AJCepbQ2lL2zk90HJfA71---_wGgY4",
  "lionpaw": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/e3a8d1a2-1956-4d58-ba27-829257a3fabc/dngtql0-0827708f-af2f-4207-9570-3dc1878ab96a.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiIvZi9lM2E4ZDFhMi0xOTU2LTRkNTgtYmEyNy04MjkyNTdhM2ZhYmMvZG5ndHFsMC0wODI3NzA4Zi1hZjJmLTQyMDctOTU3MC0zZGMxODc4YWI5NmEucG5nIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.7NTU3fZC7WmGKiuvZoLV_uuMNUn8Hx30lsJpYn4faW0",
  "pearlpaw": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/e3a8d1a2-1956-4d58-ba27-829257a3fabc/dngtqnb-e58a729d-4ecc-419c-ae25-3a34ef8df557.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiIvZi9lM2E4ZDFhMi0xOTU2LTRkNTgtYmEyNy04MjkyNTdhM2ZhYmMvZG5ndHFuYi1lNThhNzI5ZC00ZWNjLTQxOWMtYWUyNS0zYTM0ZWY4ZGY1NTcucG5nIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.TULys14VkmIBq4uRemOtBodm3Od07f9NgpGGWfxOSUk",
  "riverpaw": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/e3a8d1a2-1956-4d58-ba27-829257a3fabc/dngtqkh-a0cc6335-01a8-46d9-9b20-92aef8dea9d4.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiIvZi9lM2E4ZDFhMi0xOTU2LTRkNTgtYmEyNy04MjkyNTdhM2ZhYmMvZG5ndHFraC1hMGNjNjMzNS0wMWE4LTQ2ZDktOWIyMC05MmFlZjhkZWE5ZDQucG5nIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.jhSzsU9owHTsZDKst_Gikrx96xlTwzWsXapZ1gpnC1E",
  
  "heavyheart": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/e3a8d1a2-1956-4d58-ba27-829257a3fabc/dngtqpi-3abcc029-6ae3-4574-bb24-1b3d30cb7af8.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiIvZi9lM2E4ZDFhMi0xOTU2LTRkNTgtYmEyNy04MjkyNTdhM2ZhYmMvZG5ndHFwaS0zYWJjYzAyOS02YWUzLTQ1NzQtYmIyNC0xYjNkMzBjYjdhZjgucG5nIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.bypH38ZHzGJ0DVNWhBaXbQe8EzmZg7enjj1pErh9DOc",
  "wheekpaw": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/e3a8d1a2-1956-4d58-ba27-829257a3fabc/dngtqpy-d008fb7d-d4cb-4802-8937-05d90ee1fb99.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiIvZi9lM2E4ZDFhMi0xOTU2LTRkNTgtYmEyNy04MjkyNTdhM2ZhYmMvZG5ndHFweS1kMDA4ZmI3ZC1kNGNiLTQ4MDItODkzNy0wNWQ5MGVlMWZiOTkucG5nIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.di2e_jCucRrSRXQij2aJYOaGFMnmT8I3Jvhz2MhCj_k",
  
  BREEZECLAN: "https://f2.toyhou.se/file/f2-toyhou-se/images/129735434_rhiXgj4l2rjLi2G.png",
  MARSHCLAN: "https://f2.toyhou.se/file/f2-toyhou-se/images/129735438_czAXONgCXzrpzKu.png",
  OUTSIDER: "https://f2.toyhou.se/file/f2-toyhou-se/images/132993345_zm0gH69FF5M5Zm4.png"
}
