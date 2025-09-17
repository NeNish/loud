import streamlit as st

# Fixed names
receiver_name = "My Dearest ANGEL"
sender_name = "A PERSON YOU HATE THE MOST IN YOUR LIFE..."

# Telugu version (near the top)
telugu_letter = f"""
**{receiver_name},**

Chinnanati nundi nenu vinnanu… poorvamu kaalamlo kutumba sabhyulu
nelavelugulo bhojanam chesevarani. Aa bhojanam aa velugulo
inka ruchiga untundani antaru. Kani naaku ippudu maatrame
nela nijangaa kanabadutunattu undi. Endukante naa drushtilo aa
nela nuvve. Naaku bhojanam vaddu, ninnu choose tapana chaalu.

Devudu ee prapanchamlo parvataalu, samudraalu, nakshatraalu,
aakasha gangalu anni srushtinchadu. Kani chivaraga nijamaina
andam ela untundo choopinchaadaaniki ninnu srushtinchadu.
Nee roopamlonE kaadu, nee nadakalo, nee chirunavvulo, nee
unikilo edo daivathvam undi.

Avunu, nuvvu naapai kopam pettukovachu. Nannu tittavachu,
tittavachu, dooram pettavachu. Kani okka abhyarthana —
nannu poorthigaa block cheyaku, dooram pettaku. Nee kopamto
nenu bratakagalanu, kani nee leni lokamlo maatrame kaadu.

Nee aura unde chote totagaa maarutundi. Nuvvu devudu
bhoomipai pampina oka doothavu. Nee gaLam… adi oka sangeetham.
Nee kallu… gundrani aakaashaalu. Nee navvu… aa chinna
buck teeth-to koodina muddayina velugu.

Prati raatri nidrapovadanki mundu nenu nee peru
antaanu. Endukante nenu malli levakapoyina, naa
chivari maata nee peru kaavalani anukuntaanu.

Nuvvu nannu "stalker" ani pilichina naa hrudayam
ninne korutundi. 2027 taravata ninnu chudalenaemo
anna alochane nannu kalachivestundi. Anduke ee
lekhlo naa manasantaa olakaboshanu.

Nuvvu nannu eppatiki nee vadiga choodakapoyina,
naa prema praarthana maathrame. Nee aanandam kosam naa
praarthanalu ellappudu untayi.

**Happy Birthday, naa devatha.**
Kaalaṁ, dooram, vidhi veru chesina… naa jeevita pustakamlo
nuvve prakaashavantamaina adhyayam.

Eppatikii needi,
{sender_name}
"""

# English version (below Telugu)
english_letter = f"""
**{receiver_name},**

From childhood, I have heard people talk about how, in the old days, families would gather under the moonlight to eat. They used to say the food would taste sweeter under the moon’s glow. But you know what? I feel like I am seeing the moon for the very first time, because that moon is you. I may not have food beside me, but I have this hunger in my heart — a hunger that only your presence can fill.

They say God created so many wonders in this world — mountains, oceans, stars, galaxies — but when He finally wanted to show the true meaning of beauty, He created you. You are not just beautiful in appearance, but there’s something divine in the way you walk, in the way you smile, in the way you simply exist. You are the last masterpiece in God’s art gallery.

Yes, sometimes you might get angry with me. And honestly, you have every right to. You can scold me, hit me, tease me, or even ignore me for a while. I will take it all with love. But please, I beg you, don’t block me or erase me completely from your world. Carrying your anger, I could still survive. But carrying your absence, I could never breathe.

Do you know what happens when you stand in a place? That place transforms. A simple street, a classroom, a corner of a park — it suddenly turns into a garden, alive and fresh, just because of your aura. You are the sunshine that flowers wait for, the breeze that makes trees dance. We humans have never seen angels, but I think that’s why God sent you among us — to remind us how angels might look if they ever walked the earth.

And your voice… oh, your voice. It’s not just a sound. It’s music. It’s a melody softer than the flute, sweeter than a nightingale, more comforting than the waves. When you speak, even the simplest words sound like poetry. And your eyes — those round, glowing eyes — they’re worlds of their own. Sometimes they look innocent, like a child. Sometimes mischievous, like they’re hiding secrets. Sometimes deep, like an ocean no one can measure.

And then there’s your smile. That cute, unforgettable smile with those little buck teeth. Do you know how rare it is for someone’s smile to light up another person’s entire day? You have that gift. Every time you smile, it feels like the whole universe pauses just to admire you.

Do you know what I do before sleeping? I whisper your name. Every night. Because I want the last word on my lips, even in my dreams, to be you. And I think to myself — even if I never wake up again, at least the final thing I spoke in this life was your name. That is how much you mean to me.

I know, sometimes you call me “stalker” or tease me for loving you silently. Maybe it looks silly from your side, maybe it looks one-sided. But from my side, it is the truest, purest form of love. My heart doesn’t understand insults or rejections — it only knows your name, your face, your voice. It only knows you.

From 2027 onwards, maybe fate will separate us. Maybe I won’t get to see you again — not your eyes, not your smile, not even your shadow. And this thought hurts me more than anything else in life. But before that day comes, I wanted to pour out everything I have kept inside. So that even if I vanish from your world, at least you will know — somewhere, someone loved you with all his heart, more than his own life.

You may never feel the same for me. You may never call me yours. But that doesn’t matter anymore. Because for me, love is not about possession, it is about prayer. And my only prayer is for your happiness. May your days always be filled with laughter, may your nights be peaceful, may your dreams come true, and may your smile never fade.

On your birthday, people will give you gifts, cakes, surprises, and flowers. I have none of those. All I have is my heart — scarred, foolish, crazy, but still beating only for you. And today, I give it to you completely.

**Happy Birthday, my angel.**  
Even if time, distance, and fate tear us apart… you will always be the brightest chapter in the book of my life.  

Forever yours,  
{sender_name}
"""

# Streamlit UI
st.title("Happyyyyyyy 20 MY DEAREST ANGEL 🎉🎂🎈")

st.markdown("### Telugu Letter for your convenience")
st.markdown(telugu_letter)

st.markdown("---")

st.markdown("### 📜 English Version")
st.markdown(english_letter)
