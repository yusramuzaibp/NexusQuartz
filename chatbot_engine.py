
# ==========================================
# MULTIPLE DISEASE PREDICTION
# HEALTHCARE CHATBOT ENGINE
# ==========================================

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Healthcare Knowledge Base

# Healthcare Knowledge Base
knowledge_base =  [

    # ==========================================
    # DIABETES
    # ==========================================
    {
        "question": "What is diabetes?",
        "answer": "Diabetes is a chronic condition in which blood glucose levels become too high because the body does not produce enough insulin or cannot use insulin effectively."
    },
    {
        "question": "What are the symptoms of diabetes?",
        "answer": "Common symptoms include frequent urination, excessive thirst, increased hunger, fatigue, blurred vision and unexplained weight loss."
    },
    {
        "question": "What causes diabetes?",
        "answer": "Diabetes has different causes depending on its type. Type 1 involves autoimmune destruction of insulin-producing cells, while Type 2 involves insulin resistance and other metabolic factors."
    },
    {
        "question": "How can diabetes be prevented?",
        "answer": "Type 2 diabetes risk can be reduced through regular physical activity, balanced nutrition, maintaining a healthy weight and regular health checkups. Prevention is not guaranteed."
    },
    {
        "question": "What is insulin?",
        "answer": "Insulin is a hormone produced by the pancreas. It helps glucose move from the bloodstream into cells, where it is used for energy."
    },
    {
        "question": "What is normal blood sugar?",
        "answer": "Blood glucose reference ranges depend on whether the test is fasting, after meals or an HbA1c test. A healthcare professional should interpret results using the correct test and clinical context."
    },
    {
        "question": "What is HbA1c?",
        "answer": "HbA1c is a blood test that estimates average blood glucose levels over approximately the previous two to three months. It is commonly used to screen for and monitor diabetes."
    },
    {
        "question": "What foods should people with diabetes eat?",
        "answer": "A balanced eating pattern may include vegetables, whole grains, pulses, lean proteins and appropriate portions of fruit. Individual food choices should be discussed with a qualified healthcare professional or dietitian."
    },
    {
        "question": "Can diabetes be cured?",
        "answer": "Type 1 diabetes currently has no established cure. Some people with Type 2 diabetes can achieve remission, but this does not mean the condition is permanently cured. Medical monitoring remains important."
    },
    {
        "question": "What are the complications of diabetes?",
        "answer": "Uncontrolled diabetes can increase the risk of complications affecting the eyes, kidneys, nerves, heart and blood vessels. Regular monitoring and treatment help reduce these risks."
    },
    {
        "question": "What is the difference between Type 1 and Type 2 diabetes?",
        "answer": "Type 1 diabetes is an autoimmune condition in which the body destroys insulin-producing cells. Type 2 diabetes involves insulin resistance and often reduced insulin production over time."
    },

    # ==========================================
    # HEART DISEASE
    # ==========================================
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
    {
        "question": "What is cholesterol?",
        "answer": "Cholesterol is a waxy substance in the blood that the body needs to build cells and produce hormones. High levels of LDL cholesterol can increase cardiovascular risk."
    },
    {
        "question": "What is high blood pressure?",
        "answer": "High blood pressure, also called hypertension, occurs when the force of blood against artery walls remains consistently elevated. It often has no obvious symptoms and requires measurement for detection."
    },
    {
        "question": "What are the warning signs of a heart attack?",
        "answer": "Warning signs can include chest pressure or discomfort, pain spreading to the arm, back, neck or jaw, shortness of breath, sweating, nausea or dizziness. Seek emergency medical help immediately if a heart attack is suspected."
    },
    {
        "question": "Can heart disease be cured?",
        "answer": "Some heart conditions can be treated effectively, while others require long-term management. Treatment depends on the specific condition and may include medication, lifestyle changes or medical procedures."
    },
    {
        "question": "Does exercise help the heart?",
        "answer": "Regular physical activity can improve cardiovascular fitness, support healthy blood pressure and help manage cholesterol and body weight. Exercise should be appropriate for an individual's health condition."
    },
    {
        "question": "What is an ECG?",
        "answer": "An electrocardiogram, or ECG, records the electrical activity of the heart. It can help healthcare professionals identify certain heart rhythm problems and other abnormalities."
    },
    {
        "question": "What is a resting heart rate?",
        "answer": "Resting heart rate is the number of times the heart beats per minute while a person is resting. It varies with age, fitness, medication and health conditions."
    },

    # ==========================================
    # PARKINSON'S DISEASE
    # ==========================================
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
    {
        "question": "What is a tremor?",
        "answer": "A tremor is an involuntary rhythmic shaking movement. Tremors can have several causes and do not automatically mean a person has Parkinson's disease."
    },
    {
        "question": "Does Parkinson's disease affect speech?",
        "answer": "Parkinson's disease can affect speech, causing a softer voice, changes in clarity or difficulty expressing words. Speech therapy may help some individuals."
    },
    {
        "question": "Can Parkinson's disease affect walking?",
        "answer": "Yes. Parkinson's disease can cause slower movement, shorter steps, reduced arm swinging and balance difficulties. Physiotherapy may help improve mobility."
    },
    {
        "question": "How is Parkinson's disease managed?",
        "answer": "Management may include prescribed medication, physical therapy, occupational therapy, speech therapy and regular medical follow-up."
    },
    {
        "question": "Is Parkinson's disease hereditary?",
        "answer": "Most cases are not directly inherited, although genetic factors can contribute to some cases. Having a family member with Parkinson's does not mean someone will definitely develop it."
    },

    # ==========================================
    # GENERAL HEALTH
    # ==========================================
    {
        "question": "What is BMI?",
        "answer": "BMI stands for Body Mass Index. It is calculated using weight in kilograms divided by height in metres squared. It is a screening measure, not a complete assessment of health."
    },
    {
        "question": "How is BMI calculated?",
        "answer": "BMI is calculated by dividing body weight in kilograms by height in metres multiplied by itself. BMI is a screening tool and does not directly measure body fat."
    },
    {
        "question": "What is blood pressure?",
        "answer": "Blood pressure measures the force of blood against artery walls. It is recorded using two numbers: systolic and diastolic pressure."
    },
    {
        "question": "Why are regular health checkups important?",
        "answer": "Regular health checkups can help identify health risks, monitor existing conditions and support early medical intervention."
    },
    {
        "question": "Why is drinking water important?",
        "answer": "Water supports body temperature regulation, digestion, circulation and normal body functions. Individual hydration needs vary depending on activity, climate and health."
    },
    {
        "question": "How much sleep do adults need?",
        "answer": "Most adults need around seven to nine hours of sleep each night. Consistent, good-quality sleep supports physical and mental health."
    },
    {
        "question": "Why is exercise important?",
        "answer": "Regular physical activity supports heart health, muscle strength, bone health, mental well-being and healthy body weight."
    },
    {
        "question": "What is a balanced diet?",
        "answer": "A balanced diet includes a variety of vegetables, fruits, whole grains, protein sources and healthy fats in appropriate proportions."
    },
    {
        "question": "What is obesity?",
        "answer": "Obesity is a complex health condition involving excess body fat that may affect health. BMI can be used as a screening measure, but it should not be considered a complete diagnosis."
    },
    {
        "question": "What is dehydration?",
        "answer": "Dehydration occurs when the body loses more fluid than it takes in. Symptoms may include thirst, dark urine, dizziness and tiredness."
    },

    # ==========================================
    # PROJECT AND CHATBOT GUIDANCE
    # ==========================================
    {
        "question": "What is the purpose of this healthcare chatbot?",
        "answer": "The healthcare chatbot provides general health information about Diabetes, Heart Disease, Parkinson's Disease and common health topics. It uses a predefined knowledge base with TF-IDF vectorization and cosine similarity to identify relevant answers."
    },
    {
        "question": "How does the chatbot work?",
        "answer": "The chatbot converts stored questions and the user's question into TF-IDF vectors. It uses cosine similarity to find the closest matching question and returns its associated answer when the similarity score meets the required threshold."
    },
    {
        "question": "What is TF-IDF?",
        "answer": "TF-IDF stands for Term Frequency-Inverse Document Frequency. It is a text-processing technique that gives words importance based on how frequently they appear in a document and how uncommon they are across documents."
    },
    {
        "question": "What is cosine similarity?",
        "answer": "Cosine similarity measures how similar two text vectors are by comparing the angle between them. A higher score generally indicates greater similarity."
    },
    {
        "question": "Can the disease prediction system confirm a disease?",
        "answer": "No. The system provides preliminary machine learning-based risk predictions. Its results are not confirmed medical diagnoses and should be interpreted by a qualified healthcare professional."
    },
    {
        "question": "What diseases can this system predict?",
        "answer": "The system includes machine learning prediction modules for Diabetes, Heart Disease and Parkinson's Disease."
    },
    {
        "question": "Can I rely only on the chatbot for medical advice?",
        "answer": "No. The chatbot provides general educational information only. It cannot replace a medical examination, professional diagnosis or advice from a qualified healthcare professional."
    },
    {
        "question": "When should I consult a doctor?",
        "answer": "Consult a qualified healthcare professional if you have persistent symptoms, concerns about your health or abnormal test results. Seek emergency help for severe chest pain, serious breathing difficulty, sudden weakness or other signs of a medical emergency."
    },
    {
        "question": "Can the chatbot answer every question?",
        "answer": "No. The chatbot uses a predefined healthcare knowledge base and may not understand every question. If it cannot find a sufficiently similar question, it will ask the user to rephrase."
    },
    {
        "question": "Why does the chatbot sometimes not understand my question?",
        "answer": "The chatbot compares the user's wording with questions stored in its knowledge base. If the similarity score is below its configured threshold, it returns a fallback response. Try using simpler words or mentioning the health condition directly."
    },

    # ==========================================
    # CHATBOT SAFETY
    # ==========================================
    {
        "question": "What should I do during a medical emergency?",
        "answer": "Seek emergency medical assistance immediately. Do not delay emergency care while using this chatbot or waiting for an online response."
    },
    {
        "question": "Should I stop taking prescribed medication?",
        "answer": "Do not stop, change or adjust prescribed medication without consulting the healthcare professional responsible for your treatment."
    },
    {
        "question": "Can this chatbot recommend medicines?",
        "answer": "This chatbot does not prescribe medicines or provide personalised medication instructions. Consult a qualified healthcare professional for treatment recommendations."
    },

    # ==========================================================
    # ADDITIONAL HEALTHCARE KNOWLEDGE BASE
    # ==========================================================

    # ----------------------------------------------------------
    # DIABETES
    # ----------------------------------------------------------

    {
        "question": "What is the basic treatment for diabetes?",
        "answer": "Diabetes treatment depends on its type and the person's health. It may include a balanced diet, regular physical activity, blood glucose monitoring and doctor-prescribed medication. Type 2 diabetes management may also include weight management. Consult a healthcare professional for an individual treatment plan."
    },
    {
        "question": "Can diabetes be cured?",
        "answer": "Type 1 diabetes currently has no established cure. Type 2 diabetes can sometimes go into remission, meaning blood glucose stays below the diabetes range without glucose-lowering medication, but it can return. Regular monitoring and medical guidance remain important."
    },
    {
        "question": "When should a person with diabetes see a specialist?",
        "answer": "Consult a doctor when diabetes is newly diagnosed, blood glucose remains outside the recommended range, or symptoms are worsening. An endocrinologist may help with complex diabetes management. Eye, kidney, foot or nerve problems also need appropriate specialist assessment."
    },
    {
        "question": "What are the warning signs of diabetes?",
        "answer": "Common warning signs include frequent urination, excessive thirst, increased hunger, unexplained weight loss, tiredness and blurred vision. Some people have no symptoms. A blood glucose test is needed for diagnosis."
    },
    {
        "question": "How can diabetes be managed daily?",
        "answer": "Daily diabetes management may include balanced meals, regular physical activity, taking prescribed medicines, monitoring blood glucose as advised, attending check-ups and caring for your feet. Follow the plan provided by your healthcare professional."
    },
    {
        "question": "What happens if diabetes is left untreated?",
        "answer": "Uncontrolled diabetes can damage the eyes, kidneys, nerves, heart and blood vessels. Early diagnosis, regular monitoring and appropriate treatment can reduce the risk of complications."
    },
    {
        "question": "What lifestyle changes help control type 2 diabetes?",
        "answer": "Helpful changes include eating balanced meals with fibre-rich foods, limiting sugary drinks, exercising regularly, maintaining a healthy weight, sleeping adequately and avoiding tobacco. Lifestyle changes support treatment but do not replace prescribed medication."
    },

    # ----------------------------------------------------------
    # HEART DISEASE
    # ----------------------------------------------------------

    {
        "question": "What is the basic treatment for heart disease?",
        "answer": "Heart disease treatment depends on the specific condition and its severity. It may include heart-healthy eating, physical activity recommended by a doctor, stopping tobacco, prescribed medicines, medical procedures or surgery. A cardiologist can recommend the appropriate treatment."
    },
    {
        "question": "Can heart disease be cured?",
        "answer": "There is no single answer because heart disease includes many conditions. Some conditions can be treated very effectively, while others require lifelong management. Certain problems may be corrected with procedures or surgery, but not every type of heart disease is curable."
    },
    {
        "question": "When should someone with heart disease see a specialist?",
        "answer": "Consult a doctor for chest discomfort, unusual breathlessness, palpitations, dizziness, swelling in the legs or reduced ability to exercise. A cardiologist can assess suspected or diagnosed heart conditions. Severe or sudden symptoms require emergency medical attention."
    },
    {
        "question": "What are the warning signs of heart disease?",
        "answer": "Possible warning signs include chest pressure or discomfort, breathlessness, unusual fatigue, palpitations, dizziness and swelling in the legs. Some people have few symptoms. Sudden chest discomfort, severe breathlessness, cold sweating or fainting may indicate an emergency."
    },
    {
        "question": "How can heart disease be managed daily?",
        "answer": "Heart health can be supported through a balanced diet, suitable physical activity, avoiding tobacco, limiting excess salt, following prescribed treatment and attending regular check-ups. Exercise recommendations should be discussed with a doctor if heart disease is present."
    },
    {
        "question": "What happens if heart disease is left untreated?",
        "answer": "Depending on the condition, untreated heart disease can lead to worsening heart function, heart attack, stroke, abnormal heart rhythms or other serious complications. Medical assessment and appropriate treatment are important."
    },
    {
        "question": "Which specialist treats heart disease?",
        "answer": "A cardiologist specialises in diagnosing and treating heart conditions. Depending on the problem, a person may also need a cardiac surgeon or another specialist. A primary care doctor can help arrange the appropriate referral."
    },

    # ----------------------------------------------------------
    # PARKINSON'S DISEASE
    # ----------------------------------------------------------

    {
        "question": "What is the basic treatment for Parkinson's disease?",
        "answer": "Parkinson's disease treatment focuses on managing symptoms and maintaining quality of life. It may include doctor-prescribed medicines, physiotherapy, regular suitable exercise, occupational therapy and speech therapy. Treatment should be planned by a neurologist."
    },
    {
        "question": "Can Parkinson's disease be cured?",
        "answer": "Currently, there is no established cure that stops or reverses Parkinson's disease. However, medicines, exercise and supportive therapies can help manage symptoms and improve daily functioning."
    },
    {
        "question": "When should someone with Parkinson's disease see a specialist?",
        "answer": "Consult a neurologist if you notice persistent tremors, stiffness, slowed movements, balance problems or changes in walking. A neurologist, particularly one specialising in movement disorders, can assess the symptoms and guide treatment."
    },
    {
        "question": "What are the warning signs of Parkinson's disease?",
        "answer": "Possible early signs include a resting hand tremor, muscle stiffness, slower movement, smaller handwriting, reduced arm swing, changes in walking and reduced facial expression. These symptoms can have other causes, so medical assessment is necessary."
    },
    {
        "question": "How can Parkinson's disease be managed daily?",
        "answer": "Daily management may include taking prescribed medicines on schedule, suitable exercise, physiotherapy, balanced nutrition, fall prevention and adequate sleep. Speech or occupational therapy may also help. Follow the neurologist's recommendations."
    },
    {
        "question": "What happens if Parkinson's disease is left untreated?",
        "answer": "Without appropriate management, Parkinson's symptoms may progressively affect movement, balance, speech and daily activities. Medical care and supportive therapies can help manage symptoms and reduce some complications."
    },
    {
        "question": "Which specialist treats Parkinson's disease?",
        "answer": "A neurologist treats Parkinson's disease. A movement disorder specialist is a neurologist with additional expertise in conditions affecting movement. Physiotherapists, speech therapists and occupational therapists may also support care."
    },

    # ----------------------------------------------------------
    # GENERAL HEALTHCARE AND SAFETY
    # ----------------------------------------------------------

    {
        "question": "Can the chatbot tell me which medicine to take?",
        "answer": "No. This chatbot provides general healthcare education and cannot prescribe medicines or recommend personal dosages. A qualified healthcare professional should decide which medicine is appropriate."
    },
    {
        "question": "Should I stop my medicines if I feel better?",
        "answer": "Do not stop or change prescribed medication just because you feel better. Speak with your treating healthcare professional before making any changes."
    },
    {
        "question": "When should I seek emergency medical help?",
        "answer": "Seek emergency medical help for severe or sudden chest pain, serious breathing difficulty, fainting, sudden weakness on one side, difficulty speaking or other severe symptoms. Do not wait for a chatbot response."
    }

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