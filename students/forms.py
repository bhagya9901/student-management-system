
from django import forms
from .models import Student


class StudentForm(forms.Form):

    # <label>Name</label><br>
    # <input type="text" placeholder="Enter student's Name" name="name"><br><br>

    name = forms.CharField(
        label="Student's Name",
        widget=forms.TextInput(
            attrs={
                'placeholder': "Enter the name",
            }
        )
    )

    # <label>Roll no</label><br>
    # <input type="number" placeholder="Enter student's roll no" name="roll_no"><br><br>

    roll_no = forms.IntegerField(
        label="Student's Roll number",
        widget=forms.NumberInput(
            attrs={
                'placeholder': "Enter the roll number",
            }
        )
    )

    # <label>Marks</label><br>
    # <input type="number" placeholder="Enter student's marks" name="marks"><br><br>

    marks = forms.IntegerField(
        label="Student's marks",
        widget=forms.NumberInput(
            attrs={
                'placeholder': "Enter the marks",
            }
        )
    )

    # <label>Subjects</label><br>
    # <input type="text" placeholder="Enter student's subjects" name="subjects"><br><br>

    subjects = forms.CharField(
        label="Student's subject",
        widget=forms.TextInput(
            attrs={
                'placeholder': "Enter the subject",
            }
        )
    )

    # <label>Email</label><br>
    # <input type="email" placeholder="Enter student's email" name="email"><br><br>

    email = forms.EmailField(
        label="Student's email",
        widget=forms.EmailInput(
            attrs={
                'placeholder': "Enter the email",
            }
        )
    )

    # <label>Address</label><br>
    # <input type="text" placeholder="Enter student's address" name="address"><br><br>

    address = forms.CharField(
        label="Student's address",
        widget=forms.Textarea(
            attrs={
                'placeholder': "Enter the address",
                'rows': 5,
                'cols': 50
            }
        )
    )

    # <button type="submit">CREATE</button>


    # Roll number validation
    def clean_roll_no(self):

        roll_no = self.cleaned_data.get('roll_no')

        if roll_no < 1:
            raise forms.ValidationError(
                "Roll number must be greater than 0"
            )

        if Student.objects.filter(roll_no=roll_no).exists():
            raise forms.ValidationError("This roll number already exists")

        return roll_no


    # Marks validation
    def clean_marks(self):

        marks = self.cleaned_data.get('marks')

        if marks < 0 or marks > 100:
            raise forms.ValidationError("Marks must be in the range of 0-100")

        return marks


    # Email validation
    def clean_email(self):

        email = self.cleaned_data.get('email')

        if Student.objects.filter(email=email).exists():
            raise forms.ValidationError("This email address already exists")

        return email


# crate logic
# update logic