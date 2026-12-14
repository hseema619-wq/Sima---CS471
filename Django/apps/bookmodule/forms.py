from django import forms
from .models import Book
from django import forms
from .models import (
    Student,
    Address,
    Student2,
    PhotoItem
)

class BookForm(forms.ModelForm):

    class Meta:
        model = Book
        fields = [
            'title',
            'author',
            'price',
            'edition',
            'quantity',
            'pubdate',
            'rating',
            'publisher',
            'authors'
        ]


# TASK 1: Student Form
class StudentForm(forms.ModelForm):

    address_city = forms.CharField(
        max_length=100,
        label="City"
    )

    class Meta:
        model = Student
        fields = ['name', 'age']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance and self.instance.pk:
            self.fields['address_city'].initial = (
                self.instance.address.city
            )

    def save(self, commit=True):
        student = super().save(commit=False)

        city = self.cleaned_data['address_city']

        if student.pk and student.address_id:
            address = student.address
            address.city = city
            if commit:
                address.save()
        else:
            address = Address(city=city)
            if commit:
                address.save()

        student.address = address

        if commit:
            student.save()

        return student


# TASK 2: Student2 Form
class Student2Form(forms.ModelForm):

    class Meta:
        model = Student2
        fields = ['name', 'age', 'addresses']

        widgets = {
            'addresses': forms.CheckboxSelectMultiple()
        }


# TASK 3: Image Form
class PhotoItemForm(forms.ModelForm):

    class Meta:
        model = PhotoItem
        fields = ['title', 'description', 'image']
