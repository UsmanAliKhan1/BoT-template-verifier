def process_new_solution(problem, solution):
    #Create a "Candidate Template"
    candidate_template = thought_distillation(problem, solution)
    
    #The Authenticity Test 
    is_authentic = verify_authenticity(candidate_template)
    
    #Conditional Save
    if is_authentic:
        meta_buffer.save(candidate_template)
        print("Template verified and saved.")
    else:
        print("Template rejected: Failed authenticity test.")

def verify_authenticity(template):
    #Generate 3 synthetic test cases based on the template's topic
    test_cases = generate_variations(template.topic, count=3)
    
    #Solve them strictly using the template's steps
    score = 0
    for test in test_cases:
        result = solve_strictly(test.question, template.steps)
        if result == test.expected_answer:
            score += 1
            
    #Only pass if it gets 3/3 correct
    return score == 3
