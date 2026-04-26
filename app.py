import streamlit as st
import time

# --- Configuration de la page ---
st.set_page_config(page_title="Joyeux Anniversaire !", page_icon="🎂")

# --- CSS pour le style ---
st.markdown("""
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    .stButton>button {
        width: 100%;
        border-radius: 25px;
        background-color: #8B5CF6;
        color: white;
        border: none;
        padding: 12px;
        font-size: 18px;
        font-weight: bold;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #7C3AED;
        transform: scale(1.02);
    }
    
    h1, h2, h3 {
        color: #333;
        text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)

# --- Gestion des étapes ---
if 'step' not in st.session_state:
    st.session_state.step = 1

# --- BARRE DE PROGRESSION ---
progress = (st.session_state.step - 1) / 6
if st.session_state.step < 7:
    st.progress(progress)

# --- TITRE PRINCIPAL ---
st.title("🎂 Joyeux Anniversaire Émilie ! 🎉")
if st.session_state.step < 7:
    st.write(f"*Niveau {st.session_state.step}/6 de la préparation mentale...*")
st.write("---")

# ---------------------------------------------------------
# ÉTAPE 1 : L'ACCUEIL
# ---------------------------------------------------------
if st.session_state.step == 1:
    st.subheader("C'est ton jour !")
    st.write("Le 28 avril est une date importante. Pour célébrer ça, j'ai une surprise pour toi.")
    st.info("Mais attention, ce cadeau nécessite de passer par un sas de décompression strict.")
    
    st.write("")
    if st.button("Je suis prête à jouer ! 🎁"):
        st.session_state.step = 2
        st.rerun()

# ---------------------------------------------------------
# ÉTAPE 2 : LA DÉCONNEXION
# ---------------------------------------------------------
elif st.session_state.step == 2:
    st.subheader("Étape 1 : Le grand nettoyage")
    st.write("Actuellement, ton cerveau est plein d'articles de loi, de contrats et de fusions-acquisitions...")
    
    if st.button("Confier mes dossiers à Voltaire (pour qu'il les mange)"):
        st.success("Crunch crunch... C'est fait ! Ton esprit est libéré.")
        time.sleep(1.5)
        st.session_state.step = 3
        st.rerun()

# ---------------------------------------------------------
# ÉTAPE 3 : LE TEST DU TÉLÉPHONE
# ---------------------------------------------------------
elif st.session_state.step == 3:
    st.subheader("Étape 2 : Le Test de Résistance ")
    st.error("BIP BIP !!!! Ton téléphone sonne. C'est un client super important ... qui a une urgence juridique absolue un dimanche matin.")
    
    choix_tel = st.radio(
        "Que fais-tu ?",
        ["Je décroche juste 2 minutes pour dépanner...", 
         "Je transfère l'appel à ma tutrice jamais là.", 
         "Je jette le téléphone par la fenêtre et je mets mes lunettes de soleil."],
        index=None
    )
    
    if st.button("Valider ma réaction"):
        if choix_tel == "Je jette le téléphone par la fenêtre et je mets mes lunettes de soleil.":
            st.success("Excellente réponse ! L'art du lâcher-prise est maîtrisé 😎")
            time.sleep(2)
            st.session_state.step = 4
            st.rerun()
        elif choix_tel == None:
            st.warning("Il faut prendre une décision même si c'est pas trop on truc !")
        else:
            st.error("Mauvaise réponse ! On a dit DÉTENTE totale. Réessaie !")

# ---------------------------------------------------------
# ÉTAPE 4 : LA NÉGOCIATION AVEC VOLTAIRE
# ---------------------------------------------------------
elif st.session_state.step == 4:
    st.subheader("Étape 3 : Le Gardien du Seuil ")
    st.info("Catastrophe ! Voltaire a compris que tu allais sortir. Il s'est étalé de tout son long devant la porte de l'appart, oui imagine le mdrr, et refuse de bouger.")
    st.write("En tant que juriste, tu dois négocier un accord avec lui pour qu'il te laisse passer.")
    
    nego = st.radio(
        "Quelle est ton offre ?",
        ["Le menacer d'un procès pour entrave à la liberté de circulation", 
         "Lui expliquer gentiment qu'il doit rester sage", 
         "Le corrompre avec un gros bout de fromage"],
        index=None
    )
    
    if st.button("Négocier 🤝"):
        if nego == "Le corrompre avec un gros bout de fromage":
            st.success("Wouf ! Accord conclu. La voie est libre 🧀🐶")
            time.sleep(2)
            st.session_state.step = 5
            st.rerun()
        elif nego == None:
            st.warning("Il attend ton offre...")
        else:
            st.error("Ça ne marche pas sur un Berger Blanc Suisse. Il te regarde en remuant la queue, toujours couché devant la porte.")

# ---------------------------------------------------------
# ÉTAPE 5 : LE SAC
# ---------------------------------------------------------
elif st.session_state.step == 5:
    st.subheader("Étape 4 : L'Équipement de compétition")
    st.write("Voltaire t'a laissée passer. Pas besoin de grosse valise, on ne part pas très loin ! Que mets-tu dans ton sac ?")
    
    choix_valise = st.radio(
        "Sélectionne l'indispensable :",
        ["Mon ordinateur (au cas où)", 
         "Un maillot de bain et une énorme envie de ne rien faire", 
         "Un tailleur très chic comme a ton habitude :p"],
        index=None
    )
    
    if st.button("Fermer le sac"):
        if choix_valise == "Un maillot de bain et une énorme envie de ne rien faire":
            st.success("C'est exactement ça ! 👙")
            time.sleep(1.5)
            st.session_state.step = 6
            st.rerun()
        elif choix_valise == None:
            st.warning("Ton sac est vide !")
        else:
            st.error("Non non non... Retire ça de ton sac tout de suite.")

# ---------------------------------------------------------
# ÉTAPE 6 : L'ÉNIGME DU LIEU
# ---------------------------------------------------------
elif st.session_state.step == 6:
    st.subheader("Étape 5 : Le Mystère même si tu n'aimes pas les surprises")
    st.write("Tu as ton sac et l'esprit libre. Pas besoin de prendre le train ni l'avion. Où vas-tu ?")
    st.info("Indice : On y trouve beaucoup d'eau, de bulles et de chaleur. Mais promis, ce n'est ni la Deûle, ni ta douche !")
    
    reponse_lieu = st.text_input("Quel est ce genre d'endroit ?")
    
    if st.button("Deviner"):
        mots_cles = ["spa", "aquabiking", "waterpolo", "piscine de roubaix", "aquarium"]
        if any(x in reponse_lieu.lower() for x in mots_cles):
            st.success("Bravo ! C'est exactement ça ! 🧖‍♀️")
            time.sleep(1.5)
            st.session_state.step = 7
            st.rerun()
        elif reponse_lieu == "":
            st.warning("Tente ta chance !")
        else:
            st.error("Ce n'est pas ça... je te pensais meilleure !")

# ---------------------------------------------------------
# ÉTAPE 7 : LA RÉVÉLATION (Le Spa)
# ---------------------------------------------------------
elif st.session_state.step == 7:
    st.subheader("🎁 TA SURPRISE 🎁")
    st.write("Tu as passé toutes les épreuves avec brio même si j'aurais pu en douter...")
    
    if st.button("Clique ici pour ouvrir ton cadeau ! ✨"):
        # Animation magique
        st.balloons()
        
        st.markdown("---")
        st.markdown("""
        <div style="background-color: #E0E7FF; padding: 25px; border-radius: 15px; text-align: center; border: 3px solid #8B5CF6; box-shadow: 0px 4px 10px rgba(0,0,0,0.1);">
            <h1 style="color: #4338CA; margin-bottom: 5px;">🧖‍♀️ Un moment Spa pour toi ! 💆‍♀️</h1>
            <p style="font-size: 18px; color: #333;">
                Pas besoin de fuir Lille pour s'évader. Tu mérites de te faire chouchouter et de relâcher toute la pression. <br><br>
                Au programme : zéro stress !
            </p>
            <h3 style="color: #E11D48; margin-top: 15px;">❤️ Joyeux Anniversaire Émilie ❤️</h3>
        </div>
        """, unsafe_allow_html=True)
        
        st.caption("P.S. : Promis, j'ai acheté assez de fromage pour que Voltaire garde l'appart sans râler.")