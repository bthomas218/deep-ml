from tinygrad.tensor import Tensor
import numpy as np

def accuracy_score(y_true: Tensor, y_pred: Tensor) -> float:
    """
    Calculate the accuracy score of model predictions.
    
    Args:
        y_true: Tensor of true labels
        y_pred: Tensor of predicted labels
    
    Returns:
        Accuracy score as a float
    """
    
    return (y_true == y_pred).mean().item()