from templates.modern import generate_modern
from templates.classic import generate_classic
from templates.premium import generate_premium

def generate_flyer(template_style, **kwargs):
    if template_style == "modern":
        return generate_modern(**kwargs)
    elif template_style == "classic":
        return generate_classic(**kwargs)
    elif template_style == "premium":
        return generate_premium(**kwargs)
    else:
        raise ValueError("Unknown template style")


