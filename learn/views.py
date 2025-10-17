from django.shortcuts import render
from .models import NavbarConfig, OurStory, StorySection, ContainerSection, Footer

def ourstory_view(request):
    navbar = NavbarConfig.objects.first()
    story = OurStory.objects.first()
    story_section = StorySection.objects.first()
    containers = ContainerSection.objects.all().order_by("order")[:6]
    footer = Footer.objects.last()

    context = {
        "navbar": navbar,
        "story": story,
        "story_section": story_section,
        "containers": containers,
        "footer": footer,
    }

    return render(request, "learn/ourstory.html", context)




#..................... activities.......................................



from django.shortcuts import render
from .models import ActivitySection, Activity, Footer, NavbarConfig

def activities_view(request):
    navbar = NavbarConfig.objects.first()
    footer = Footer.objects.last()

    section = ActivitySection.objects.first()
    items = section.items.all() if section else []
    activities = Activity.objects.all().order_by('-created_at')

    return render(request, "learn/activities.html", {
        "navbar": navbar,
        "footer": footer,
        "section": section,
        "items": items,
        "activities": activities,
    })


#..................... party time.......................................



from django.shortcuts import render
from .models import  Footer, NavbarConfig ,PartyItem, Quote,ContentSection

def partytime_view(request):
    navbar = NavbarConfig.objects.first()
    footer = Footer.objects.last()
    party_items = PartyItem.objects.all()[:4] 
    quotes = Quote.objects.all().order_by('-created_at')
    sections = ContentSection.objects.all().order_by('-created_at')

    return render(request, "learn/partytime.html", {
        "navbar": navbar,
        "footer": footer,
        "party_items": party_items,
        "quotes": quotes,
        "sections": sections,
 })



 #..................... gallery.......................................



from django.shortcuts import render
from .models import GalleryContent
from .models import NavbarConfig, Footer,VideoSection,GalleryContainer,GalleryVideo, GalleryKural

def gallery_view(request):
    navbar = NavbarConfig.objects.first()
    footer = Footer.objects.last()
    content = GalleryContent.objects.first() 
    video_section = VideoSection.objects.first()
    containers = GalleryContainer.objects.all()
    videos = GalleryVideo.objects.all()
    kurals = GalleryKural.objects.all()

    return render(request, 'learn/gallery.html', {
        'navbar': navbar,
        'footer': footer,
        'content': content,
        "video_section": video_section,
        'containers': containers,
        'videos': videos,
        'kurals': kurals,
    })



#..................... advisor........................


from django.shortcuts import render
from .models import NavbarConfig, Footer,AdvisorKural,AdvisorContainer

def advisor_view(request):
    navbar = NavbarConfig.objects.first()
    footer = Footer.objects.last()
    kurals = AdvisorKural.objects.all()
    containers = AdvisorContainer.objects.all()
   
    return render(request, 'learn/advisor.html', {
        'navbar': navbar,
        'footer': footer,
        'kurals': kurals,
        'containers': containers,
       
    })




#..................... Donate........................



from django.shortcuts import render
from .models import NavbarConfig , Footer , CommentSection , Advisor ,BlockBox

def donate_view(request):
    navbar = NavbarConfig.objects.first()
    footer = Footer.objects.last()
    comments = CommentSection.objects.all()
    advisors = Advisor.objects.all().order_by('-created_at')
    blocks = BlockBox.objects.all()
  
   
    return render(request, 'learn/donate.html', {
        'navbar': navbar,
        'footer': footer,
        'comments': comments,
        "advisors": advisors,
        "blocks": blocks,
       
        
       
    })





#..................... Donate........................



from django.shortcuts import render
from .models import NavbarConfig , Footer

def contact_view(request):
    navbar = NavbarConfig.objects.first()
    footer = Footer.objects.last()
   
  
    return render(request, 'learn/contact.html', {
        'navbar': navbar,
        'footer': footer,
       
       
    })
