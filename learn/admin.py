from django.contrib import admin
from .models import NavbarConfig

@admin.register(NavbarConfig)
class NavbarConfigAdmin(admin.ModelAdmin):
    list_display = [
        "logo", "our_story", "activities", "party_time",
        "gallery", "advisor", "donate", "lets_connect"
    ]
    fieldsets = (
        ("Logo Section", {"fields": ("logo",)}),
        ("Navbar Links", {
            "fields": (
                "our_story",
                "activities",
                "party_time",
                "gallery",
                "advisor",
                "donate",
                "lets_connect",
            )
        }),
    )


from django.contrib import admin
from .models import OurStory
@admin.register(OurStory)
class OurStoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle_ta', 'subtitle_en')
    fields = ('title', 'subtitle_ta', 'subtitle_en')

# ...........

from django.contrib import admin
from .models import PartyHall

@admin.register(PartyHall)
class PartyHallAdmin(admin.ModelAdmin):
    list_display = ('title', 'capacity')
    fieldsets = (
        ("Hall Details", {
            'fields': ('title', 'description', 'capacity')
        }),
        ("Images", {
            'fields': ('main_image', 'side_image1', 'side_image2')
        }),
    )



from django.contrib import admin
from .models import ContainerSection

@admin.register(ContainerSection)
class ContainerSectionAdmin(admin.ModelAdmin):
    list_display = ("order", "name", "topic")
    search_fields = ("name", "topic", "subcontent")
    ordering = ("order",)


from django.contrib import admin
from .models import Footer

@admin.register(Footer)
class FooterAdmin(admin.ModelAdmin):
    list_display = ("play_learn_title", "contact_email_1", "contact_phone")
    search_fields = ("play_learn_title", "contact_email_1", "contact_phone")
    ordering = ("play_learn_title",)



#......................... activities.............................


from django.contrib import admin
from .models import ActivitySection, ActivityItem

class ActivityItemInline(admin.TabularInline):
    model = ActivityItem
    extra = 20 
    fields = ("order", "name", "description", "image")
    ordering = ("order",)

@admin.register(ActivitySection)
class ActivitySectionAdmin(admin.ModelAdmin):
    list_display = ("title",)
    inlines = [ActivityItemInline]



from django.contrib import admin
from .models import Activity

@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ('title_ta', 'title_en', 'created_at')
    search_fields = ('title_ta', 'title_en')

    fieldsets = (
        ('Tamil Content', {
            'fields': ( 'description_ta',),
        }),
        ('English Content', {
            'fields': ( 'description_en',),
        }),
    )


#......................... party time.............................


from django.contrib import admin
from .models import PartyItem

@admin.register(PartyItem)
class PartyItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')



from django.contrib import admin
from .models import Quote

@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ('english_text', 'tamil_text', 'created_at')
    search_fields = ('english_text', 'tamil_text')
    fieldsets = (
        ('English Text', {
            'fields': ('english_text',),
        }),
        ('Tamil Text', {
            'fields': ('tamil_text',),
        }),
    )


from django.contrib import admin
from .models import ContentSection

@admin.register(ContentSection)
class ContentSectionAdmin(admin.ModelAdmin):
    list_display = ('topic', 'created_at')
    fieldsets = (
        ('Left Side Images', {
            'fields': ('large_image', 'small_image1', 'small_image2'),
        }),
        ('Right Side Text', {
            'fields': ('topic', 'subtopic'),
        }),
    )



#.........................gallery.............................



from django.contrib import admin
from .models import GalleryContent

@admin.register(GalleryContent)
class GalleryContentAdmin(admin.ModelAdmin):
    list_display = ( 'subtitle_tamil', 'subtitle_english')
    fields = ( 'subtitle_tamil', 'subtitle_english')



from django.contrib import admin
from .models import VideoSection

@admin.register(VideoSection)
class VideoSectionAdmin(admin.ModelAdmin):
    fields = ( "video", "content")


from django.contrib import admin
from .models import GalleryContainer

@admin.register(GalleryContainer)
class GalleryContainerAdmin(admin.ModelAdmin):
    fields = ('image', 'subcontent')


from django.contrib import admin
from .models import GalleryVideo

@admin.register(GalleryVideo)
class GalleryVideoAdmin(admin.ModelAdmin):
    fields = ( 'video', 'description')



from django.contrib import admin
from .models import GalleryKural

@admin.register(GalleryKural)
class GalleryKuralAdmin(admin.ModelAdmin):
    list_display = ( 'english_kural', 'tamil_kural')
    fields = ( 'english_kural', 'tamil_kural')


#..................... advisor........................


from django.contrib import admin
from .models import AdvisorKural

@admin.register(AdvisorKural)
class AdvisorKuralAdmin(admin.ModelAdmin):
    list_display = ( 'english_kural', 'tamil_kural')
    fields = ( 'english_kural', 'tamil_kural')


from django.contrib import admin
from .models import AdvisorContainer

@admin.register(AdvisorContainer)
class AdvisorContainerAdmin(admin.ModelAdmin):
    list_display = ('topic', 'subtopic', 'image_preview')
    fields = ('topic', 'subtopic', 'image')

    def image_preview(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" width="80" height="80" style="object-fit:cover;border-radius:8px;" />'
        return "No Image"
    image_preview.allow_tags = True
    image_preview.short_description = "Preview"




#..................... Donate........................



from django.contrib import admin
from .models import CommentSection

@admin.register(CommentSection)
class CommentSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'layout', 'image_preview')
    fields = ('title', 'subcontent', 'image', 'layout')

    def image_preview(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" width="80" height="80" style="object-fit:cover; border-radius:8px;" />'
        return "No Image"
    image_preview.allow_tags = True
    image_preview.short_description = "Preview"




from django.contrib import admin
from .models import Advisor

@admin.register(Advisor)
class AdvisorAdmin(admin.ModelAdmin):
    list_display = ("id", "english_kural", "tamil_kural", "created_at")
    search_fields = ("english_kural", "tamil_kural")




from django.contrib import admin
from .models import BlockBox

@admin.register(BlockBox)
class BlockBoxAdmin(admin.ModelAdmin):
    list_display = ("id", "created_at")
    fieldsets = (
        ("Left Side – Image", {"fields": ("image",)}),
        ("Right Side – Content Block 1", {"fields": ("subcontent1", "name1")}),
        ("Right Side – Content Block 2", {"fields": ("subcontent2", "name2")}),
        ("Right Side – Content Block 3", {"fields": ("subcontent3", "name3")}),
    )
