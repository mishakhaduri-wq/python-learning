exam_scores = {"ანა": 91, "ლუკა": 45, "მარიამი": 78, "ნიკა": 39, "საბა": 60}
results = {}
for name, score in exam_scores.items():
    if score >= 51:
        results[name] = "ჩააბარა"
    else:
        results[name] = "ჩაიჭრა"
print(results)