import re #Regular Expression module.
            #તેનો ઉપયોગ text માંથી unwanted characters દૂર કરવા માટે થશે.

#CTR
def ctr(clicks,impression):
      """Calculate Click Through Rate (CTR) in percentage."""

      #isinstance() ચેક કરે છે કે value કયા data type ની છે.
      if not isinstance(clicks,(int,float)) or  not isinstance(impression,(int,float)):
            raise TypeError("click and impresion must be number.")

      if clicks < 0 or impression <= 0:
            raise ValueError("invalid values.")

      if clicks > impression:
            raise ValueError("clicks cannot be greter than impression.")

      return (clicks/impression)*100

#CPC
def cpc(spend,clicks):
      """Calculate Cost Per Click (CPC)."""

      if not isinstance(spend,(int,float)) or not isinstance(clicks,(int,float)):
            raise TypeError("clicks and spend must be number.")

      if spend<0 or clicks<=0:
            raise ValueError("invalid values.")

      return spend/clicks

#CPL
def cpl(spend,leads):
       """Calculate Cost Per Lead (CPL)."""

       if not isinstance(spend,(int,float)) or not isinstance(leads,(int,float)):
             raise TypeError("spend and leads must be number.")

       if spend<0 or leads<=0:
             raise ValueError("invalid vaiues.")

       return spend/leads

#ROI
def roi(revenue,cost):
        """Calculate Return on Investment (ROI) in percentage."""

        if not isinstance(revenue,(int,float)) or not isinstance(cost,(int,float)):
              raise TypeError("reveneu and cost must be number.")

        if revenue<0 or cost<=0:
              raise ValueError("invalid values.")

        return ((revenue-cost)/cost)*100

#slugify
def slugify(text):
      """Convert text into a URL-friendly slug."""

      if not isinstance(text,str):
            raise TypeError("text must be a string.")

      text=text.strip().lower()
      text=re.sub(r"[^a-z0-9]+","-",text)
      return text.strip("-")

#clean keyword
def clean_keywords(items):
      """Remove extra spaces, lowercase, remove duplicates and sort keywords."""

      if not isinstance(items,list):
            raise TypeError("items must be list.")

      cleaned=[]

      for item in items:
            if not isinstance(item,str):
                  raise TypeError("every keyword must be a string.")

            word=item.strip().lower()

            if word!="" and word not in cleaned:
                  cleaned.append(word)

      cleaned.sort()
      return cleaned

#meta title
def meta_title_ok(text):
    """Check whether a meta title has 50 to 60 characters."""

    if not isinstance(text, str):
        raise TypeError("Text must be a string.")

    length = len(text.strip())
    return 50 <= length <= 60

#word count
def word_count(text):
    """Count the number of words in a text."""

    if not isinstance(text, str):
        raise TypeError("Text must be a string.")

    return len(text.split())