import logging

from anymail.exceptions import AnymailError
from django.core.exceptions import ValidationError
from django.forms import ImageField
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView as AuthLoginView
from Base_App.models import BookTable, AboutUs, Feedback, ItemList, Items, Cart
from django.contrib.auth import logout
from django.urls import reverse_lazy
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from Base_App.forms import BookingForm

logger = logging.getLogger(__name__)

class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

def add_to_cart(request):
    if request.method == 'POST' and request.user.is_authenticated:
        item_id = request.POST.get('item_id')
        item = get_object_or_404(Items, id=item_id)
        
        print(f'Item ID: {item_id}')  # Debug print
        print(f'Item: {item.Item_name}, Price: {item.Price}')  # Debug print

        # Retrieve or initialize the cart from the session
        cart = request.session.get('cart', {})
        print(f'Cart before update: {cart}')  # Debug print

        # Update the cart
        if item_id in cart:
            cart[item_id]['quantity'] += 1
        else:
            cart[item_id] = {
                'name': item.Item_name,
                'price': item.Price,
                'quantity': 1
            }

        request.session['cart'] = cart
        print(f'Cart after update: {cart}')  # Debug print

        return JsonResponse({'message': 'Item added to cart', 'cart': cart})
    else:
        print('Invalid request')  # Debug print
        return JsonResponse({'error': 'Invalid request'}, status=400)


def get_cart_items(request):
    if request.user.is_authenticated:
        session_cart = request.session.get("cart")
        if session_cart:
            items = [
                {
                    **item,
                    "total": item["quantity"] * item["price"],
                }
                for item in session_cart.values()
            ]
            return JsonResponse({"items": items})

        cart_items = Cart.objects.filter(user=request.user).select_related("item")
        items = [
            {
                'name': cart_item.item.Item_name,
                'quantity': cart_item.quantity,
                'price': cart_item.item.Price,
                'total': cart_item.quantity * cart_item.item.Price,
            }
            for cart_item in cart_items
        ]
        return JsonResponse({'items': items}, safe=False)
    return JsonResponse({'error': 'User not authenticated'}, status=401)

class LoginView(AuthLoginView):
    template_name = 'login.html'
    def get_success_url(self):
        # Check if the user is an admin
        if self.request.user.is_staff:
            return reverse_lazy('admin:index')  # Redirects to the Django admin panel
        return reverse_lazy('Home')  # Redirects to the home page if not an admin

def LogoutView(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('Home')  # Redirect to a page after logout, e.g., the home page

def SignupView(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome, {user.username}!')
            return redirect('Home')
        else:
            messages.error(request, 'Error during signup. Please try again.')
    else:
        form = UserCreationForm()
    return render(request, 'login.html', {'form': form, 'tab': 'signup'})


def HomeView(request):
    items =  Items.objects.all()
    list = ItemList.objects.all()
    review = Feedback.objects.all().order_by('-id')[:5]
    return render(request, 'home.html',{'items': items, 'list': list, 'review': review})


def AboutView(request):
    data = AboutUs.objects.all()
    return render(request, 'about.html',{'data': data})


def MenuView(request):
    items =  Items.objects.all()
    list = ItemList.objects.all()
    return render(request, 'menu.html', {'items': items, 'list': list})


def BookTableView(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = BookTable.objects.create(
                Name=form.cleaned_data["user_name"],
                Phone_number=form.cleaned_data["phone_number"],
                Email=form.cleaned_data["user_email"],
                Total_person=form.cleaned_data["total_person"],
                Booking_date=form.cleaned_data["booking_data"],
            )

            confirmation = "Booking request submitted successfully!"
            if settings.EMAIL_BACKEND != "django.core.mail.backends.dummy.EmailBackend":
                email_message = (
                    f"Hello {booking.Name},\n\nYour booking has been successfully received.\n"
                    f"Total persons: {booking.Total_person}\n"
                    f"Booking date: {booking.Booking_date}\n\nThank you for choosing us!"
                )
                try:
                    sent = send_mail(
                        "Booking Confirmation",
                        email_message,
                        settings.DEFAULT_FROM_EMAIL,
                        [booking.Email],
                    )
                except (AnymailError, OSError) as error:
                    logger.warning("Booking email failed for booking %s (%s)", booking.pk, type(error).__name__)
                else:
                    if sent:
                        confirmation += " Please check your confirmation email."
            messages.success(request, confirmation)
            return redirect("Feedback_Form")

        for errors in form.errors.values():
            for error in errors:
                messages.error(request, error)

    return render(request, "book_table.html")


def FeedbackView(request):
    if request.method == 'POST':
        # Get data from the form
        name = request.POST.get('User_name')
        feedback = request.POST.get('Description')  # Assuming 'Feedback' field is a description
        rating = request.POST.get('Rating')
        image = request.FILES.get('Selfie')  # 'Selfie' field from the form

        if image:
            try:
                if not settings.FEEDBACK_IMAGE_UPLOADS_ENABLED:
                    raise ValidationError("Feedback image uploads are unavailable.")
                image = ImageField().clean(image)
            except ValidationError as error:
                messages.error(request, error.messages[0])
                return redirect("Feedback_Form")

        # Check if the name is provided
        if name != '':
            # Save the feedback data to the Feedback model
            feedback_data = Feedback(
                User_name=name,
                Description=feedback,
                Rating=rating,
                Image=image  # Save the uploaded image
            )
            feedback_data.save()

            # Add success message
            messages.success(request, 'Feedback submitted successfully!')

            # Optionally, you can redirect or return a success message
            return redirect("Feedback_Form")

    return render(request, "feedback.html", {
        "feedback_image_uploads_enabled": settings.FEEDBACK_IMAGE_UPLOADS_ENABLED,
    })

