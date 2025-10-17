#.............. nav section.....................

from django.db import models

class NavbarConfig(models.Model):
    logo = models.ImageField("Logo", upload_to="navbar/", blank=True, null=True)
    our_story = models.CharField("Our Story", max_length=100, default="Our Story")
    activities = models.CharField("Activities", max_length=100, default="Activities")
    party_time = models.CharField("Party Time", max_length=100, default="Party Time")
    gallery = models.CharField("Gallery", max_length=100, default="Gallery")
    advisor = models.CharField("Advisor", max_length=100, default="Advisor")
    donate = models.CharField("Donate", max_length=100, default="Donate")
    lets_connect = models.CharField("Let's Connect", max_length=100, default="Let's Connect")

    def __str__(self):
        return "Navbar Configuration"



#.............. our story.....................

from django.db import models
class OurStory(models.Model):
    title = models.CharField("Title", max_length=200)
    subtitle_ta = models.TextField("Subtitle (Tamil)", blank=True, null=True, default="")
    subtitle_en = models.TextField("Subtitle (English)", blank=True, null=True, default="")

    def __str__(self):
        return self.title

# ............


from django.db import models
class PartyHall(models.Model):
    title = models.CharField("Hall Title", max_length=200)
    description = models.TextField("Hall Description")

    main_image = models.ImageField("Main Hall Image", upload_to="partyhall/")
    side_image1 = models.ImageField("Side Image 1", upload_to="partyhall/", blank=True, null=True)
    side_image2 = models.ImageField("Side Image 2", upload_to="partyhall/", blank=True, null=True)

    capacity = models.CharField("Capacity / Info", max_length=100, blank=True, null=True)

    def __str__(self):
        return self.title



from django.db import models
class ContainerSection(models.Model):
    name = models.CharField("Name / Title", max_length=200)
    topic = models.CharField("Topic / Heading", max_length=200)
    image = models.ImageField("Image", upload_to="container_sections/", blank=True, null=True)
    subcontent = models.TextField("Sub Content / Description", blank=True)
    order = models.PositiveIntegerField("Display Order", default=1)

    class Meta:
        verbose_name = "Container Section"
        verbose_name_plural = "Container Sections"
        ordering = ['order']

    def __str__(self):
        return f"{self.order}. {self.name} ({self.topic})"


#.............. Footer.....................


from django.db import models
class Footer(models.Model):
    logo = models.ImageField(upload_to="footer_logos/", blank=True, null=True)
    play_learn_title = models.CharField(max_length=100, default="Play & Learn")
    play_learn_description = models.TextField(blank=True, null=True)

    quick_link_1 = models.CharField(max_length=100, blank=True, null=True)
    quick_link_2 = models.CharField(max_length=100, blank=True, null=True)
    quick_link_3 = models.CharField(max_length=100, blank=True, null=True)
    quick_link_4 = models.CharField(max_length=100, blank=True, null=True)
    quick_link_5 = models.CharField(max_length=100, blank=True, null=True)
    quick_link_6 = models.CharField(max_length=100, blank=True, null=True)
    quick_link_7 = models.CharField(max_length=100, blank=True, null=True)

    navigate_text = models.TextField(blank=True, null=True)
    location_address = models.TextField(blank=True, null=True)

    contact_email_1 = models.EmailField(blank=True, null=True)
    contact_email_2 = models.EmailField(blank=True, null=True)
    contact_phone = models.CharField(max_length=20, blank=True, null=True)

    copyright_text = models.CharField(max_length=255, blank=True, null=True)
    developer_info = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.play_learn_title




#..................... activities........................


from django.db import models
class ActivitySection(models.Model):
    title = models.CharField(max_length=200, help_text="Main title for Activities section")
    subtitle = models.TextField(blank=True, help_text="Optional subtitle or description")

    def __str__(self):
        return self.title


class ActivityItem(models.Model):
    section = models.ForeignKey(ActivitySection, on_delete=models.CASCADE, related_name="items")
    name = models.CharField(max_length=200, help_text="Activity name")
    description = models.TextField(blank=True, help_text="Short description")
    image = models.ImageField(upload_to="activities/", blank=True, null=True)
    order = models.PositiveIntegerField(default=0, help_text="Display order (1-20)")

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.order}. {self.name}"



from django.db import models

class Activity(models.Model):
    # Tamil content
    title_ta = models.CharField("Title (Tamil)", max_length=200)
    description_ta = models.TextField("Description (Tamil)", blank=True)
    image_ta = models.ImageField("Image (Tamil)", upload_to="activities/", blank=True, null=True)

    # English content
    title_en = models.CharField("Title (English)", max_length=200)
    description_en = models.TextField("Description (English)", blank=True)
    image_en = models.ImageField("Image (English)", upload_to="activities/", blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title_en





#..................... party time........................


from django.db import models
class PartyItem(models.Model):
    name = models.CharField("Name", max_length=200)
    image = models.ImageField("Image", upload_to="partytime/")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


from django.db import models
class Quote(models.Model):
    english_text = models.TextField("English Text")
    tamil_text = models.TextField("Tamil Text")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.english_text[:50]


from django.db import models

class ContentSection(models.Model):
    # Left side images
    large_image = models.ImageField("Large Image", upload_to="content/left/")
    small_image1 = models.ImageField("Small Image 1", upload_to="content/left/", blank=True, null=True)
    small_image2 = models.ImageField("Small Image 2", upload_to="content/left/", blank=True, null=True)

    # Right side content
    topic = models.CharField("Topic / Title", max_length=200)
    subtopic = models.TextField("Subtopic / Description", blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.topic



#..................... gallery........................


from django.db import models
class GalleryContent(models.Model):
    title = models.CharField("Gallery Title", max_length=200)
    subtitle_tamil = models.TextField("Subtitle (Tamil)", blank=True, null=True, default="")
    subtitle_english = models.TextField("Subtitle (English)", blank=True, null=True, default="")

    def __str__(self):
        return self.title


from django.db import models
class VideoSection(models.Model):
    title = models.CharField("Title", max_length=200, default="My Video Section")
    video = models.FileField("Upload Video", upload_to="videos/", blank=True, null=True)
    content = models.TextField("Content", blank=True, null=True)

    def __str__(self):
        return self.title


from django.db import models
class GalleryContainer(models.Model):
    title = models.CharField("Title", max_length=200, default="Gallery Section")
    image = models.ImageField("Image", upload_to="gallery/", blank=True, null=True)
    subcontent = models.TextField("Subcontent", blank=True, null=True)

    def __str__(self):
        return self.title


from django.db import models
class GalleryVideo(models.Model):
    title = models.CharField("Title", max_length=200)
    video = models.FileField("Upload Video", upload_to="gallery/videos/")
    description = models.TextField("Description / Content", blank=True, null=True)

    def __str__(self):
        return self.title



from django.db import models

class GalleryKural(models.Model):
    title = models.CharField("Title", max_length=200)
    english_kural = models.TextField("English Kural", blank=True, null=True)
    tamil_kural = models.TextField("Tamil Kural", blank=True, null=True)

    def __str__(self):
        return self.title


#..................... advisor........................

from django.db import models

class AdvisorKural(models.Model):
    title = models.CharField("Title", max_length=200)
    english_kural = models.TextField("English Kural", blank=True, null=True)
    tamil_kural = models.TextField("Tamil Kural", blank=True, null=True)

    def __str__(self):
        return self.title


from django.db import models

class AdvisorContainer(models.Model):
    topic = models.CharField("Topic", max_length=200)
    subtopic = models.TextField("Subtopic", blank=True)
    image = models.ImageField("Image", upload_to="advisor_containers/", blank=True, null=True)

    class Meta:
        verbose_name = "Advisor Container"
        verbose_name_plural = "Advisor Containers"

    def __str__(self):
        return self.topic



#..................... Donate........................


from django.db import models

class CommentSection(models.Model):
    LAYOUT_CHOICES = [
        ('left', 'Image Left'),
        ('right', 'Image Right'),
    ]

    title = models.CharField("Title", max_length=200)
    subcontent = models.TextField("Subcontent", blank=True, null=True)
    image = models.ImageField("Image", upload_to="comment_sections/", blank=True, null=True)
    layout = models.CharField("Layout Type", max_length=5, choices=LAYOUT_CHOICES, default='left')

    class Meta:
        verbose_name = "Comment Section"
        verbose_name_plural = "Comment Sections"

    def __str__(self):
        return f"{self.title} ({self.layout})"




from django.db import models

class Advisor(models.Model):
    english_kural = models.TextField("English Kural")
    tamil_kural = models.TextField("Tamil Kural")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Kural {self.id}"




from django.db import models

class BlockBox(models.Model):
    # Left-side image
    image = models.ImageField("Block Image", upload_to="blockbox/", blank=True, null=True)

    # Right-side content blocks
    subcontent1 = models.TextField("Subcontent 1", blank=True, null=True)
    name1 = models.CharField("Name 1", max_length=200, blank=True, null=True)

    subcontent2 = models.TextField("Subcontent 2", blank=True, null=True)
    name2 = models.CharField("Name 2", max_length=200, blank=True, null=True)

    subcontent3 = models.TextField("Subcontent 3", blank=True, null=True)
    name3 = models.CharField("Name 3", max_length=200, blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"BlockBox Section {self.id}"
