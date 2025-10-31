from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.authtoken.views import obtain_auth_token # استيراد الدالة للحصول على الرمز

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # 1. نقطة نهاية للحصول على الرمز (Token Endpoint)
    # يتم استخدام هذا المسار لإرسال اسم المستخدم وكلمة المرور والحصول على Token
    path('api/auth/token/', obtain_auth_token, name='obtain_token'), 
    
    # مسار API الرئيسي الذي يضم جميع التطبيقات
    path('api/v1/', include('program_api.urls')),
    path('api/v1/', include('member_api.urls')),

    # مسار إضافي لتوجيه الصفحة الرئيسية مباشرة إلى API الأعضاء
    path('', include('member_api.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)