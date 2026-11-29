def bayes_theorem(priors: list[float], likelihoods: list[float]) -> list[float]:
    """
    Calculate posterior probabilities using Bayes' Theorem.
    
    Args:
        priors: Prior probabilities P(H_i) for each hypothesis
        likelihoods: Likelihoods P(E|H_i) for each hypothesis
        
    Returns:
        Posterior probabilities P(H_i|E) for each hypothesis
    """
    scores = []

    for i in range(len(priors)):
        scores.append(priors[i] * likelihoods[i])

    total = sum(scores)

    if total == 0:
        return [0.0] * len(priors)

    posteriors = []

    for score in scores:
        posteriors.append(round(score /total, 3))

    return posteriors