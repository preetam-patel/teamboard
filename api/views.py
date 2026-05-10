from django.contrib.auth.models import User
from django.contrib.auth import authenticate

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from rest_framework_simplejwt.tokens import RefreshToken


from .serializers import RegisterSerializer, KBEntrySerializer
from django.db.models import Count
from .permissions import IsAdminUser


class RegisterView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            username = serializer.validated_data["username"]

            if User.objects.filter(username=username).exists():
                return Response(
                    {"error": "Username already exists"},
                    status=400
                )

            user = User.objects.create_user(
                username=username,
                password=serializer.validated_data["password"],
                email=serializer.validated_data["email"]
            )

            company = user.company
            company.company_name = serializer.validated_data["company_name"]
            company.save()

            refresh = RefreshToken.for_user(user)

            return Response({
                "username": user.username,
                "company_name": company.company_name,
                "api_key": company.api_key,
                "access": str(refresh.access_token)
            }, status=201)

        return Response(serializer.errors, status=400)


class LoginView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(
            username=username,
            password=password
        )

        if not user:
            return Response(
                {"error": "Invalid credentials"},
                status=401
            )

        refresh = RefreshToken.for_user(user)

        return Response({
            "access": str(refresh.access_token),
            "company_name": user.company.company_name,
            "api_key": user.company.api_key
        })
        
class KBQueryView(APIView):

    def post(self, request):
        search_term = request.data.get("search")

        if not search_term or search_term.strip() == "":
            return Response(
                {"error": "search field required"},
                status=400
            )

        company = request.user.company

        with transaction.atomic():
            results = KBEntry.objects.filter(
                Q(question__icontains=search_term) |
                Q(answer__icontains=search_term)
            )

            count = results.count()

            QueryLog.objects.create(
                company=company,
                search_term=search_term,
                results_count=count
            )

        serializer = KBEntrySerializer(results, many=True)

        return Response({
            "search": search_term,
            "count": count,
            "results": serializer.data
        })
        
    class UsageSummaryView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):

        total_queries = QueryLog.objects.aggregate(
            total=Count("id")
        )["total"]

        active_companies = (
            QueryLog.objects
            .values("company")
            .distinct()
            .count()
        )

        top_search_terms = (
            QueryLog.objects
            .values("search_term")
            .annotate(count=Count("id"))
            .order_by("-count")[:5]
        )

        return Response({
            "total_queries": total_queries,
            "active_companies": active_companies,
            "top_search_terms": top_search_terms
        })