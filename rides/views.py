from http.client import HTTPResponse
from django.shortcuts import render ,redirect
from .models import Ride
from .forms import RideForm
from .forms import DriverForm
import json
from django.http import JsonResponse
from .models import Driver
from django.views.decorators.csrf import csrf_exempt
from .serializers import DriverSerializer
import csv
from django.http import HttpResponse
from .models import Driver
from rest_framework.decorators import api_view ,parser_classes,permission_classes
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated ,AllowAny
from rest_framework.viewsets import ModelViewSet
from rest_framework.pagination import PageNumberPagination
import pytesseract
from PIL import Image
import pandas as pd
import csv

def ride_list(request):
    # Database se saari rides fetch karna
    rides = Ride.objects.all()
    
    # In rides ko ek HTML page (template) par bhejna
    context = {'rides': rides}
    return render(request, 'ride_list.html', context)

def create_ride(request):
    if request.method == 'POST':
        # Agar request POST hai, toh user ne data bheja hai. Form mein data daalo.
        form = RideForm(request.POST)  #instance of form
        if form.is_valid():
            form.save() # Data sahi hai toh database mein save kar do
            return redirect('ride_list') # Save karne ke baad wapas list wale page par bhej do
    else:
        # Agar aam request (GET) hai, toh ek khaali form bana kar bhejo
        form = RideForm()

    context = {'form': form}
    return render(request, 'ride_form.html', context)




#-----------------------------------traverse the data (expamle)-------------
def driver_list(request):
    drivers=Driver.objects.all()
    context = {
        "drivers": drivers   # Pass data to template
    }

    return render(request, "driver_list.html", context)

#crud without serializer or rest api
#-------------------------------------create driver-------------------------------
# @csrf_exempt
# def create_driver(request):
#     if request.method == "POST":
#         data = json.loads(request.body)

#         driver = Driver.objects.create(
#             name=data.get("name"),
#             license_number=data.get("license_number"),
#             phone_number=data.get("phone_number")
#         )

#         return JsonResponse({
#             "message": "Driver created",
#             "id": driver.id
#         })

# @csrf_exempt
# def create_driver(request):
#     if request.method == "POST":
#         try:
#             name = request.POST.get("name")
#             license_number = request.POST.get("license_number")
#             phone_number = request.POST.get("phone_number")
#             document = request.FILES.get("document")  # 👈 important

#             driver = Driver.objects.create(
#                 name=name,
#                 license_number=license_number,
#                 phone_number=phone_number,
#                 document=document
#             )

#             return JsonResponse({
#                 "message": "Driver created",
#                 "id": driver.id
#             })

#         except Exception as e:
#             return JsonResponse({"error": str(e)}, status=400)
    
# #------------------------------------------get driver------------------------------------
# @csrf_exempt
# def get_drivers(request):
#     drivers = Driver.objects.all().values()
#     # print(drivers)

#     return JsonResponse({
#         "data": list(drivers)
#     })
# #-------------------------------------------get single driver---------------------------------------------------
# def get_driver(request, driver_id):
#     try:
#         driver = Driver.objects.values().get(id=driver_id)

#         return JsonResponse({
#             "data": driver
#         })

#     except Driver.DoesNotExist:
#         return JsonResponse({
#             "error": "Driver not found"
#         }, status=404)
# #-------------------------------------------update driver---------------------------------------------------
# @csrf_exempt
# def update_driver(request, driver_id):
#     if request.method == "PUT":
#         data = json.loads(request.body)

#         try:
#             driver = Driver.objects.get(id=driver_id)
#             driver.name = data.get("name", driver.name)
#             driver.license_number = data.get("license_number", driver.license_number)
#             driver.phone_number = data.get("phone_number", driver.phone_number)
#             driver.save()

#             return JsonResponse({
#                 "message": "Driver updated"
#             })

#         except Driver.DoesNotExist:
#             return JsonResponse({
#                 "error": "Driver not found"
#             }, status=404)
        
# #-------------------------------------------delete driver---------------------------------------------------
# @csrf_exempt
# def delete_driver(request, driver_id):
#     if request.method == "DELETE":
#         try:
#             driver = Driver.objects.get(id=driver_id)
#             driver.delete()

#             return JsonResponse({
#                 "message": "Driver deleted"
#             })

#         except Driver.DoesNotExist:
#             return JsonResponse({
#                 "error": "Driver not found"
#             }, status=404)
        
#-------------------------------------------get drivers using serializer---------------------------------------------------
def get_drivers_serializer(request):
    drivers = Driver.objects.all()
    serializer = DriverSerializer(drivers, many=True)

    return JsonResponse({
        "data": serializer.data
    })


#-----------------------------------------------------------for testing url mapping------------------------------------
# def test_view(request):
#     # return HTTPResponse("This is a test view to check URL mapping.")
#     return JsonResponse({
#         "message": "This is a test view to check URL mapping."
#     })


#--------------------------------------------------for testing purpose cookie---------------------------------------------------
from django.http import HttpResponse


# 1. Set Cookie
def set_cookie(request):
    response = HttpResponse("Cookie Set Successfully")

    response.set_cookie(
        key='username',
        value='test',
        max_age=3600,        # 1 hour
        httponly=True,
        samesite='Lax'
    )

    return response


# 2. Get Cookie
def get_cookie(request):
    username = request.COOKIES.get('username', 'Not Found')
    return HttpResponse(f"Username: {username}")


# 3. Delete Cookie
def delete_cookie(request):
    response = HttpResponse("Cookie Deleted")
    response.delete_cookie('username')
    return response


#-----------------------------------------------------example of CSV file---------------------------------------------
# import csv
# from django.http import HttpResponse
# from .models import Driver


@csrf_exempt
def export_drivers_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="drivers.csv"'

    writer = csv.writer(response)
    writer.writerow(['ID', 'Name', 'Phone','License Number'])  # Header row

    drivers = Driver.objects.all().values_list('id', 'name', 'phone_number', 'license_number')  # Fetching only required fields

    for driver in drivers:
        writer.writerow(driver)

    return response


#----------------------------------------CRUD REST API in one class with different functions----------------------------------------------
class DriverListAPIView(APIView):
    def get(self, request):
        drivers = Driver.objects.all().values()
    # print(drivers)

        return JsonResponse({
            "data": list(drivers)
        })
    
    def post(self, request):
        if request.method == "POST":
            try:
                name = request.POST.get("name")
                license_number = request.POST.get("license_number")
                phone_number = request.POST.get("phone_number")
                document = request.FILES.get("document")  # 👈 important

                driver = Driver.objects.create(
                    name=name,
                    license_number=license_number,
                    phone_number=phone_number,
                    document=document
                )

                return JsonResponse({
                    "message": "Driver created",
                    "id": driver.id
                })

            except Exception as e:
                return JsonResponse({"error": str(e)}, status=400)
    
    def put(self, request, driver_id):
        if request.method == "PUT":
            data = json.loads(request.body)

            try:
                driver = Driver.objects.get(id=driver_id)
                driver.name = data.get("name", driver.name)
                driver.license_number = data.get("license_number", driver.license_number)
                driver.phone_number = data.get("phone_number", driver.phone_number)
                driver.save()

                return JsonResponse({
                    "message": "Driver updated"
                })

            except Driver.DoesNotExist:
                return JsonResponse({
                    "error": "Driver not found"
                }, status=404)
    
    def delete(self, request, driver_id):
        if request.method == "DELETE":
            try:
                driver = Driver.objects.get(id=driver_id)
                driver.delete()

                return JsonResponse({
                    "message": "Driver deleted"
                })

            except Driver.DoesNotExist:
                return JsonResponse({
                    "error": "Driver not found"
                }, status=404)
            


#---------------------------------------------REST API (CRUD)--------------------------------------------------------------
# CREATE
@api_view(['POST'])
@parser_classes([MultiPartParser, FormParser])
def create_driver(request):
    serializer = DriverSerializer(data=request.data)
    
    if serializer.is_valid():
        driver = serializer.save()
        return Response({
            "message": "Driver created",
            "data": serializer.data
        }, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# LIST
# @api_view(['GET'])
# def list_drivers(request):
#     drivers = Driver.objects.all()
#     serializer = DriverSerializer(drivers, many=True)
#     return Response(serializer.data)




#LIST USING PAGINATION
@api_view(['GET'])
def list_drivers(request):
    drivers = Driver.objects.all().order_by('-id')  # important for consistent pagination

    paginator = PageNumberPagination()
    paginator.page_size = 5  # adjust as needed

    paginated_drivers = paginator.paginate_queryset(drivers, request)
    serializer = DriverSerializer(paginated_drivers, many=True)

    return paginator.get_paginated_response(serializer.data)


# RETRIEVE
@api_view(['GET'])
def get_driver(request, driver_id):
    try:
        driver = Driver.objects.get(id=driver_id)
    except Driver.DoesNotExist:
        return Response({"error": "Driver not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = DriverSerializer(driver)
    return Response(serializer.data)


# UPDATE
@api_view(['PUT'])
@parser_classes([MultiPartParser, FormParser])
def update_driver(request, driver_id):
    try:
        driver = Driver.objects.get(id=driver_id)
    except Driver.DoesNotExist:
        return Response({"error": "Driver not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = DriverSerializer(driver, data=request.data, partial=True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            "message": "Driver updated",
            "data": serializer.data
        })

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# DELETE
@api_view(['DELETE'])
def delete_driver(request, driver_id):
    try:
        driver = Driver.objects.get(id=driver_id)
    except Driver.DoesNotExist:
        return Response({"error": "Driver not found"}, status=status.HTTP_404_NOT_FOUND)

    driver.delete()
    return Response({"message": "Driver deleted"}, status=status.HTTP_204_NO_CONTENT)




#--------------------------------------------------API Client---------------------------------------------
# class DriverAPITest(APITestCase):

#     def test_create_driver(self):
#         url = reverse('driver-list')  # your URL name

#         payload = {
#             "name": "Ramesh Shukla",
#             "license_number": "LIC345",
#             "phone_number": "9876543233"
#         }

#         response = self.client.post(url, payload, format='json')

#         assert response.status_code == status.HTTP_201_CREATED
#         assert response.data["name"] == "Ramesh Shukla"


#-------------------------------------create permissions-----------------------------------------
@api_view(['GET'])
@permission_classes([AllowAny])  # evryone can access this view
def public_view(request):
    return Response({"message": "This view is accessible to everyone."})


@api_view(['GET'])
@permission_classes([IsAuthenticated])  # only authenticated(login) users can access this view
def private_view(request):
    return Response({"message": "This view is accessible only to authenticated users."})



#----------------------------------------------routing(automatic)--------------------------------------------------
class DriverViewSet(ModelViewSet):
    queryset = Driver.objects.all()
    serializer_class = DriverSerializer


#----------------------------------------------OCR (Optical Character Recognition)--------------------------------------------------
@api_view(['POST'])
def ocr_test(request):
    file = request.FILES.get('file')

    if not file:
        return Response({"error": "File required"}, status=400)

    image = Image.open(file)
    text = pytesseract.image_to_string(image)

    return Response({
        "text": text
    })


#----------------------------------------------------import---------------------------------------------------
@api_view(['POST'])
def import_drivers(request):
    file = request.FILES.get('file')

    if not file:
        return Response({"error": "File is required"}, status=400)

    try:
        # Detect file type
        if file.name.endswith('.csv'):
            df = pd.read_csv(file)
        else:
            df = pd.read_excel(file)

    except Exception as e:
        return Response({"error": f"Invalid file: {str(e)}"}, status=400)

    success = []
    errors = []

    for index, row in df.iterrows():
        data = {
            "name": row.get("name"),
            "license_number": row.get("license_number"),
            "phone_number": row.get("phone_number"),
        }

        serializer = DriverSerializer(data=data)

        if serializer.is_valid():
            serializer.save()
            success.append(data)
        else:
            errors.append({
                "row": index + 1,
                "errors": serializer.errors
            })

    return Response({
        "created": len(success),
        "failed": len(errors),
        "errors": errors
    }, status=status.HTTP_200_OK)

#----------------------------------------------------export(excel)---------------------------------------------------
def export_drivers_excel(request):
    drivers = Driver.objects.all().values()

    df = pd.DataFrame(list(drivers))

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename="drivers.xlsx"'

    df.to_excel(response, index=False)

    return response
#-----------------------------------------------------export(csv)------------------------------------------------------------
def export_drivers_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="drivers.csv"'

    writer = csv.writer(response)
    writer.writerow(['name', 'license_number', 'phone_number'])

    drivers = Driver.objects.all()

    for driver in drivers:
        writer.writerow([
            driver.name,
            driver.license_number,
            driver.phone_number
        ])

    return response

