from django.shortcuts import render
from .forms import HouseForm
from .ml_model import predict_price


def index(request):
    form = HouseForm()
    return render(request, 'predictor/index.html', {'form': form})


def predict(request):
    form = HouseForm(request.POST or None)
    result = None
    error = None

    if request.method == 'POST':
        if form.is_valid():
            try:
                result = predict_price(form.cleaned_data)
                # Pass form data back for display
                result['inputs'] = form.cleaned_data
            except FileNotFoundError as e:
                error = str(e)
            except Exception as e:
                error = f"Prediction error: {str(e)}"

    return render(request, 'predictor/result.html', {
        'form': form,
        'result': result,
        'error': error,
    })


def history(request):
    """Simple example page for prediction history (extend with DB model)"""
    return render(request, 'predictor/history.html', {})
