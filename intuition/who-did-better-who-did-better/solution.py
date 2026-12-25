import statistics as stats 
def standout(score, class_scores):
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusual it is: 0 = average, positive = above
    return (score - stats.mean(class_scores)) / stats.pstdev(class_scores) 
