from django import forms

class PredictPropertyPriceFform(forms.Form):
    area = forms.FloatField(label="Area (sq ft)")
    bedrooms = forms.IntegerField(label="Number of Bedrooms")
    bathrooms = forms.IntegerField(label="Number of Bathrooms")
    stories = forms.IntegerField(label="Number of Stories")
    mainroad = forms.ChoiceField(label="Near Main Road?", choices=[('yes','Yes'),('no','No')])
    guestroom = forms.ChoiceField(label="Guest Room?", choices=[('yes','Yes'),('no','No')])
    basement = forms.ChoiceField(label="Basement?", choices=[('yes','Yes'),('no','No')])
    hotwaterheating = forms.ChoiceField(label="Hot Water Heating?", choices=[('yes','Yes'),('no','No')])
    airconditioning = forms.ChoiceField(label="Air Conditioning?", choices=[('yes','Yes'),('no','No')])
    parking = forms.IntegerField(label="Parking Spaces")
    prefarea = forms.ChoiceField(label="Preferred Area?", choices=[('yes','Yes'),('no','No')])
    furnishingstatus = forms.ChoiceField(
        label="Furnishing Status",
        choices=[('furnished','Furnished'), ('semi-furnished','Semi-Furnished'), ('unfurnished','Unfurnished')]
    )
