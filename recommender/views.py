from django.shortcuts import render
from .forms import PatientForm
from .model_utils import load_model, preprocess_input

try:
    model, scaler = load_model()
    model_load_error = None
except Exception as e:
    model = None
    scaler = None
    model_load_error = str(e)

def predict_view(request):
    result = None
    score = None
    error = model_load_error
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            if model is None:
                error = "Model not loaded. Check that diabetes_model.pkl exists in the recommender/ folder."
            else:
                cleaned = form.cleaned_data
                X = preprocess_input(cleaned, scaler)
                pred = model.predict(X)[0]
                result = "Diabetic" if int(pred) == 1 else "Not Diabetic"

                # if probability is available
                if hasattr(model, "predict_proba"):
                    prob = model.predict_proba(X)[0][1] if model.classes_.shape[0] > 1 else model.predict_proba(X)[0][0]
                    score = float(prob)
                elif hasattr(model, "decision_function"):
                    try:
                        score = float(model.decision_function(X)[0])
                    except Exception:
                        score = None
    else:
        form = PatientForm()

    return render(request, 'recommender/form.html', {
        'form': form,
        'result': result,
        'score': score,
        'error': error
    })
