# AI Learning System - Main Application Entry Point
"""
Main learning assessment program with friendly, encouraging tone.
This is the entry point that orchestrates the entire learning flow.
"""
import time
from learning_system import FullyAILearningSystem
from models import UserResponse


def main():
    """Main learning assessment program with friendly, encouraging tone"""
    print("=== 🌟 Welcome to Your Personal AI Learning Companion! ===")
    print("Hi there! I'm your friendly AI tutor, and I'm excited to help you learn! 🤗")
    print(
        "I'll create a completely personalized assessment just for you - no templates, everything made special for your learning journey!\n"
    )

    # Initialize the AI system
    learning_system = FullyAILearningSystem()

    # Get learning topic with encouraging tone
    print("📚 What exciting topic would you like to explore and learn about?")
    print(
        "💡 Feel free to be specific! For example: 'Python programming', 'Evolution for Class 9', 'Machine Learning basics', etc."
    )
    topic = input("\n✨ Tell me what interests you: ").strip()

    if not topic:
        topic = "Machine Learning"
        print(f"No worries! Let's start with: {topic} 😊")

    print(
        f"\n🎯 Wonderful choice! Let's explore your current understanding of: {topic}"
    )
    print(
        "✨ Remember, this isn't a test - it's a chance for me to understand how I can help you learn better!"
    )
    print(
        "🤗 Just do your best, and don't worry if you don't know something - that's what learning is for!\n"
    )

    # Generate questions using AI
    questions = learning_system.generate_smart_questions(topic, 4)

    print(f"=== 📝 Let's Chat About {topic}! ===")
    print(
        "I'll ask you a few questions to understand what you already know. Take your time and answer as best as you can! 🌟\n"
    )

    # Interactive Q&A with encouraging tone
    responses = []
    total_start = time.time()

    for i, question in enumerate(questions, 1):
        print(
            f"💬 Question {i} of {len(questions)} [{question.difficulty.upper()} LEVEL]:"
        )
        print(f"❓ {question.text}")
        print(f"🎯 Why I'm asking: {question.purpose}")
        print("\n💭 Take a moment to think, and share what you know:")

        # Get user answer with encouragement
        answer = input("Your thoughts: ").strip()
        if not answer:
            answer = "I'm not sure about this one"
            print(
                "That's totally okay! Not knowing something is the first step to learning it! 😊"
            )

        # AI evaluation with encouraging tone
        score, reasoning = learning_system.evaluate_answer_ai(question, answer)
        responses.append(UserResponse(question.id, answer, score, reasoning))

        print(f"\n📊 Your score: {score}/10")
        print(f"💝 {reasoning}")

        if i < len(questions):
            print("\n" + "✨" * 30 + " Next Question " + "✨" * 30 + "\n")

    print(
        "\n🎉 Great job completing the assessment! You should be proud of your effort! 🌟"
    )

    # Generate AI assessment with encouraging tone
    assessment = learning_system.generate_assessment_ai(responses, topic)

    # Display results with warmth and encouragement
    print(f"\n=== 🎓 Your Personal Learning Assessment for {topic} ===")
    print("Here's what I discovered about your amazing learning journey:")

    print(f"\n🎯 Your Current Level: {assessment.overall_level.value.title()}")
    print(f"🎈 Confidence Level: {assessment.confidence_score:.1f}/1.0")
    print(f"\n💪 Your Superpowers (Strengths):")
    for i, strength in enumerate(assessment.strengths, 1):
        print(f"   {i}. {strength}")

    print(f"\n🌱 Exciting Growth Opportunities:")
    for i, weakness in enumerate(assessment.weaknesses, 1):
        print(f"   {i}. {weakness}")

    print(f"\n🔍 Learning Adventures Ahead (Gaps to Fill):")
    for i, gap in enumerate(assessment.learning_gaps, 1):
        print(f"   {i}. {gap}")

    print(f"\n🎯 Your Priority Focus Areas:")
    for i, focus in enumerate(assessment.recommended_focus_areas, 1):
        print(f"   {i}. {focus}")

    print(f"\n🌟 Personal Message from Your AI Teacher:")
    print(f"   {assessment.detailed_analysis}")

    # Generate AI roadmap with encouraging tone
    roadmap = learning_system.generate_roadmap_ai(topic, assessment)

    print(f"\n=== 🗺️  Your Personalized Learning Adventure Map ===")
    print(
        "Here's your step-by-step journey to mastering this topic! Each step is designed just for you:"
    )

    for i, step in enumerate(roadmap, 1):
        print(f"\n🌟 Step {i}: {step.title}")
        print(f"   📖 What You'll Discover: {step.description}")
        print(f"   ⏰ Time Investment: {step.estimated_time}")
        print(f"   📚 Your Learning Resources:")
        for j, resource in enumerate(step.resources, 1):
            print(f"      {j}. {resource}")
        print(f"   ✅ You'll Know You've Succeeded When:")
        for j, criterion in enumerate(step.success_criteria, 1):
            print(f"      {j}. {criterion}")

    total_time = time.time() - total_start
    print(f"\n🎊 Congratulations! Your complete personalized assessment is ready!")
    print(
        f"⚡ Generated in {total_time:.1f} seconds with love and care by your AI teacher!"
    )
    print(
        f"🚀 Everything was created specifically for you - no templates, just personalized guidance!"
    )
    print(
        f"\n🌟 Remember: Learning is a journey, not a destination. You're doing amazing!"
    )
    print(
        f"🌈 Your {topic} adventure starts now - I believe in you! Go make it happen! ✨"
    )
    print(
        f"\n🤗 Feel free to come back anytime for more personalized learning support!"
    )


if __name__ == "__main__":
    main()
