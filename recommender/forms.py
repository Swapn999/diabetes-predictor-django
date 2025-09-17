from django import forms

class PatientForm(forms.Form):
    pregnancies = forms.IntegerField(
        label='Pregnancies',
        min_value=0,
        max_value=20,
        help_text='Enter between 0 and 20'
    )
    glucose = forms.FloatField(
        label='Glucose',
        min_value=0,
        max_value=200,
        help_text='Enter between 0 and 200'
    )
    blood_pressure = forms.FloatField(
        label='Blood Pressure',
        min_value=0,
        max_value=122,
        help_text='Enter between 0 and 122'
    )
    skin_thickness = forms.FloatField(
        label='Skin Thickness',
        min_value=0,
        max_value=99,
        help_text='Enter between 0 and 99'
    )
    insulin = forms.FloatField(
        label='Insulin',
        min_value=0,
        max_value=846,
        help_text='Enter between 0 and 846'
    )
    bmi = forms.FloatField(
        label='BMI',
        min_value=0,
        max_value=67.1,
        help_text='Enter between 0 and 67.1'
    )
    dpf = forms.FloatField(
        label='Diabetes Pedigree Function',
        min_value=0.0,
        max_value=2.5,
        help_text='Enter between 0.0 and 2.5'
    )
    age = forms.IntegerField(
        label='Age',
        min_value=21,
        max_value=100,
        help_text='Enter between 21 and 100'
    )
