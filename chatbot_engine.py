
# ==========================================
# MULTIPLE DISEASE PREDICTION
# HEALTHCARE CHATBOT ENGINE
# ==========================================

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Healthcare Knowledge Base
knowledge_base = [

    # DIABETES
    {
        "question": "What is diabetes?",
        "answer": "Diabetes is a chronic condition in which blood glucose levels become too high because the body does not produce enough insulin or cannot use insulin effectively."
    },
    {
        "question": "What are the symptoms of diabetes?",
        "answer": "Common symptoms include frequent urination, excessive thirst, increased hunger, fatigue, blurred vision and unexplained weight loss."
    },
    {
        "question": "How can diabetes be prevented?",
        "answer": "Type 2 diabetes risk can be reduced through regular physical activity, balanced nutrition, maintaining a healthy weight and regular health checkups. Prevention is not guaranteed."
    },
    {
        "question": "What causes diabetes?",
        "answer": "Diabetes has different causes depending on its type. Type 1 involves autoimmune destruction of insulin-producing cells, while Type 2 involves insulin resistance and other metabolic factors."
    },

    # HEART DISEASE
    {
        "question": "What is heart disease?",
        "answer": "Heart disease refers to conditions affecting the heart, including coronary artery disease, heart rhythm disorders and problems with heart structure."
    },
    {
        "question": "What are the symptoms of heart disease?",
        "answer": "Symptoms may include chest discomfort, shortness of breath, fatigue, dizziness and irregular heartbeat. Sudden chest pain or breathing difficulty requires urgent medical attention."
    },
    {
        "question": "What causes heart disease?",
        "answer": "Risk factors include high blood pressure, high cholesterol, smoking, diabetes, physical inactivity and family history."
    },
    {
        "question": "How can heart disease be prevented?",
        "answer": "Risk can be reduced through physical activity, a balanced diet, avoiding tobacco, managing blood pressure and cholesterol, and regular medical checkups."
    },

    # PARKINSON'S DISEASE
    {
        "question": "What is Parkinson's disease?",
        "answer": "Parkinson's disease is a progressive neurological disorder that affects movement and is associated with changes in dopamine-producing brain cells."
    },
    {
        "question": "What are the symptoms of Parkinson's disease?",
        "answer": "Common symptoms include tremors, muscle stiffness, slowed movement and balance difficulties. Symptoms vary between individuals."
    },
    {
        "question": "What causes Parkinson's disease?",
        "answer": "The exact cause is not fully understood. A combination of genetic and environmental factors may contribute."
    },
    {
        "question": "Can Parkinson's disease be cured?",
        "answer": "There is currently no established cure for Parkinson's disease, but medications, rehabilitation and other treatments can help manage symptoms."
    },

    # GENERAL HEALTH
    {
        "question": "What is BMI?",
        "answer": "BMI stands for Body Mass Index. It is calculated using weight in kilograms divided by height in metres squared. It is a screening measure, not a complete assessment of health."
    },
    {
        "question": "Why are regular health checkups important?",
        "answer": "Regular health checkups can help identify health risks, monitor existing conditions and support early medical intervention."
    },
    {
        "question": "What is blood pressure?",
        "answer": "Blood pressure measures the force of blood against artery walls. It is recorded using two numbers: systolic and diastolic pressure."
    },
    {
        "question": "Can this chatbot diagnose diseases?",
        "answer": "No. This chatbot provides general healthcare information only. It cannot diagnose diseases or replace advice from a qualified healthcare professional."
    },

    # ==========================================
    # TREATMENT AND MANAGEMENT
    # ==========================================

    # DIABETES TREATMENT

    {
        "question": "How is diabetes treated?",
        "answer": "Diabetes treatment depends on its type and the individual's health. It may include lifestyle changes, regular blood glucose monitoring, prescribed medicines or insulin. A doctor should determine the appropriate treatment."
    },
    {
        "question": "Can diabetes be controlled without medication?",
        "answer": "Some people with Type 2 diabetes may manage their blood glucose through nutrition, physical activity and weight management, especially in early stages. However, medication may still be necessary. Never stop prescribed treatment without medical advice."
    },
    {
        "question": "What medicines are used to treat diabetes?",
        "answer": "Diabetes medicines may include metformin and other glucose-lowering medications. Insulin is essential for Type 1 diabetes and may also be prescribed for some people with Type 2 diabetes. The choice depends on individual medical needs."
    },
    {
        "question": "When is insulin required for diabetes?",
        "answer": "Insulin is essential for people with Type 1 diabetes. It may also be required for people with Type 2 diabetes when other treatments are insufficient or during certain medical situations. A healthcare professional determines the need."
    },
    {
        "question": "Can diet and exercise help control diabetes?",
        "answer": "Yes. A balanced diet, regular physical activity and maintaining a healthy weight can help manage blood glucose levels. These measures complement medical treatment and do not replace prescribed medication when needed."
    },
    {
        "question": "How often should a person with diabetes check blood sugar?",
        "answer": "Blood glucose monitoring frequency depends on the diabetes type, treatment plan and individual health. Some people need daily checks, while others may follow a different schedule recommended by their doctor."
    },

    # HEART DISEASE TREATMENT

    {
        "question": "How is heart disease treated?",
        "answer": "Treatment depends on the specific heart condition and its severity. It may involve prescribed medication, lifestyle changes, cardiac rehabilitation, medical procedures or surgery. A cardiologist should recommend an appropriate treatment plan."
    },
    {
        "question": "What treatments are available for heart disease?",
        "answer": "Heart disease treatments may include medicines to manage blood pressure or cholesterol, lifestyle modifications, angioplasty, stenting, bypass surgery or other procedures depending on the condition."
    },
    {
        "question": "Can heart disease be treated with medication?",
        "answer": "Yes. Many heart conditions can be managed with prescribed medicines that help control blood pressure, cholesterol, heart rhythm or blood clot risk. Medication should only be taken as directed by a healthcare professional."
    },
    {
        "question": "Can lifestyle changes improve heart health?",
        "answer": "Yes. Regular suitable exercise, a balanced diet, avoiding tobacco, limiting excess salt and managing blood pressure and cholesterol can support heart health. Follow medical advice before beginning exercise if you have a heart condition."
    },
    {
        "question": "When might heart surgery be required?",
        "answer": "Heart surgery may be considered when a condition cannot be adequately managed through medication or less invasive procedures. The decision depends on the diagnosis, severity, test results and the patient's overall health."
    },
    {
        "question": "Is cardiac rehabilitation helpful?",
        "answer": "Cardiac rehabilitation is a medically supervised programme that may include exercise training, education and lifestyle guidance. It can help eligible patients recover and improve their cardiovascular health."
    },

    # PARKINSON'S DISEASE TREATMENT

    {
        "question": "How is Parkinson's disease treated?",
        "answer": "Parkinson's disease has no established cure, but symptoms can be managed through prescribed medication, physiotherapy, occupational therapy, speech therapy and, for selected patients, surgical treatments."
    },
    {
        "question": "What medicines are used for Parkinson's disease?",
        "answer": "Levodopa combined with carbidopa is a commonly used treatment for Parkinson's disease. Other medicines may also be prescribed depending on symptoms and individual needs. Treatment should be managed by a neurologist."
    },
    {
        "question": "Can physiotherapy help Parkinson's patients?",
        "answer": "Yes. Physiotherapy can help people with Parkinson's disease work on balance, walking, flexibility, strength and mobility. The programme should be adapted to the individual's abilities and medical condition."
    },
    {
        "question": "What is deep brain stimulation?",
        "answer": "Deep brain stimulation is a surgical treatment in which electrodes are placed in specific brain areas to help manage certain Parkinson's symptoms. It is suitable only for selected patients after specialist evaluation."
    },
    {
        "question": "Can exercise help manage Parkinson's symptoms?",
        "answer": "Regular suitable physical activity may help maintain mobility, flexibility, balance and overall well-being in people with Parkinson's disease. Exercise should be adapted to individual needs, preferably with professional guidance."
    },
    {
        "question": "How often should Parkinson's patients visit a neurologist?",
        "answer": "Follow-up frequency depends on symptoms, treatment response and disease progression. Regular appointments with a neurologist help monitor symptoms and adjust treatment when necessary."
    },


]

print("Knowledge base loaded successfully!")
print("Total questions:", len(knowledge_base))
# Initialize TF-IDF vectorizer
vectorizer = TfidfVectorizer()

# Extract questions from the knowledge base
questions = [item["question"] for item in knowledge_base]

# Convert questions into TF-IDF vectors
question_vectors = vectorizer.fit_transform(questions)

print("TF-IDF vectorization completed!")
print("Vector shape:", question_vectors.shape)
# Import cosine similarity
from sklearn.metrics.pairwise import cosine_similarity


def get_best_match(user_question):
    # Convert user's question into a TF-IDF vector
    user_vector = vectorizer.transform([user_question])

    # Compare user question with all knowledge-base questions
    similarity_scores = cosine_similarity(
        user_vector,
        question_vectors
    )

    # Find the index of the highest similarity score
    best_match_index = similarity_scores.argmax()

    # Get the similarity score
    best_score = similarity_scores[0][best_match_index]

    # Get the matching answer
    # Set minimum similarity threshold
    THRESHOLD = 0.60

    if best_score < THRESHOLD:
        return (
        "I'm sorry, I couldn't understand your question. "
        "I can help with diabetes, heart disease, Parkinson's "
        "disease and general health topics. Please try rephrasing.",
        best_score
    )

    best_answer = knowledge_base[best_match_index]["answer"]
    

    return best_answer, best_score

if __name__ == "__main__":
    test_questions = [
        "What are the symptoms of diabetes?",
        "How do I repair a car engine?",
        "What causes heart disease?",
        "Tell me about the weather today."
    ]

    for question in test_questions:
        answer, score = get_best_match(question)

        print("\nQuestion:", question)
        print("Answer:", answer)
        print("Similarity:", round(float(score), 3))