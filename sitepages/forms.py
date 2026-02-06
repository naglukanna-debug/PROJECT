from django import forms

STATUS_CHOICES = [
    ("civil", "Цивільний"),
    ("transfer", "Переведення"),
    ("szch", "СЗЧ"),
]

SPECIALTY_CHOICES = [
    ("infantry", "Піхота / штурм"),
    ("engineer", "Інженерні роботи"),
    ("medic", "Медик"),
    ("uav", "БпЛА"),
    ("signals", "Зв’язок"),
    ("logistics", "Логістика"),
    ("it", "IT / кібер"),
    ("other", "Інше"),
]


class RecruitRequestForm(forms.Form):
    # Honeypot
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            "tabindex": "-1",
            "autocomplete": "off",
            "aria-hidden": "true",
            "style": "position:absolute;left:-9999px;opacity:0;height:0;width:0;pointer-events:none;",
        })
    )

    name = forms.CharField(
        label="ПІБ",
        max_length=120,
        widget=forms.TextInput(attrs={
            "placeholder": "Прізвище Ім’я По батькові",
            "autocomplete": "name",
            "inputmode": "text",
            "required": "required",
        })
    )

    phone = forms.CharField(
        label="Номер телефону",
        max_length=32,
        widget=forms.TextInput(attrs={
            "placeholder": "+380…",
            "autocomplete": "tel",
            "inputmode": "tel",
            "required": "required",
        })
    )

    birth_date = forms.DateField(
        label="Дата народження",
        widget=forms.DateInput(attrs={
            "type": "date",
            "autocomplete": "bday",
            "required": "required",
        })
    )

    email = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={
            "placeholder": "name@example.com",
            "autocomplete": "email",
            "inputmode": "email",
            "required": "required",
        })
    )

    status = forms.ChoiceField(
        label="Статус",
        choices=STATUS_CHOICES,
        widget=forms.Select(attrs={"required": "required"})
    )

    specialty = forms.ChoiceField(
        label="Спеціальність",
        choices=SPECIALTY_CHOICES,
        widget=forms.Select(attrs={"required": "required"})
    )

    message = forms.CharField(
        label="Повідомлення (опційно)",
        required=False,
        widget=forms.Textarea(attrs={
            "placeholder": "Коротко: місто, досвід, бажана роль, контакти у месенджері…",
            "rows": 4,
        })
    )

    def clean_website(self):
        val = self.cleaned_data.get("website", "")
        if val:
            raise forms.ValidationError("Spam detected.")
        return val
