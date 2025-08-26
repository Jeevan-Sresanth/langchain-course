from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_perplexity import ChatPerplexity

load_dotenv()

def main():
    print("Hello from langchain-course!")
    information ="""Satoru is a very tall, lean, and muscular man in his late twenties who is considered relatively attractive, mainly due to his facial features. He has snow-white hair and the Six Eyes, which are a vibrant blue color. Satoru usually covers his eyes with a black blindfold, which props up his hair and gives it a spikier appearance. Satoru wears sunglasses and lets his hair down to the base of his neck when sporting a casual look.

While working, Satoru wears a dark blue zip-up jacket with a high collar, which is also fairly broad. He wears matching slim-fit black pants and black dress boots. Before switching over to a simple blindfold, Satoru used to wear bandages over his eyes. Satoru enjoys wearing expensive clothing[6] and has several casual looks he pairs with wearing his sunglasses. As a Tokyo Jujutsu High student, Satoru wore the standard school uniform with his sunglasses before adopting any makeshift blindfold.

During the Shinjuku Showdown Arc, Gojo didn’t wear his blindfold, letting his hair fall and eyes shown. He wore a tight-fitting black shirt, white baggy training pants with a black belt weaved through the waist, and black martial arts slippers, similar to Toji Fushiguro’s attire.
    """
    summary_template = """
    given the information  {information} about a person i want to create a short summary of the person's appearance and personality.
    """
    summary_prompt_template = ChatPromptTemplate.from_template(summary_template)

    llm=ChatPerplexity(model="sonar", temperature=0)
    chain = summary_prompt_template | llm
    response = chain.invoke(input={"information": information})
    print(response.content)



if __name__ == "__main__":
    main()
