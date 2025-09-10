import re
import numpy as np
from urllib.parse import urlparse

def extract_features(url: str):
    parsed = urlparse(url)
    hostname = parsed.netloc
    path = parsed.path
    query = parsed.query

    # ------------------------------
    # Feature Calculations
    # ------------------------------

    NumDots = url.count(".")
    SubdomainLevel = hostname.count(".") - 1 if hostname else 0
    PathLevel = path.count("/")
    UrlLength = len(url)
    NumDash = url.count("-")
    NumDashInHostname = hostname.count("-")
    AtSymbol = 1 if "@" in url else 0
    TildeSymbol = 1 if "~" in url else 0
    NumUnderscore = url.count("_")
    NumPercent = url.count("%")
    NumQueryComponents = query.count("&") + (1 if query else 0)
    NumAmpersand = url.count("&")
    NumHash = url.count("#")
    NumNumericChars = sum(c.isdigit() for c in url)
    NoHttps = 1 if not url.startswith("https") else 0
    RandomString = 1 if re.search(r"[A-Za-z0-9]{8,}", url) else 0
    IpAddress = 1 if re.match(r"^\d{1,3}(\.\d{1,3}){3}", hostname) else 0
    DomainInSubdomains = 1 if "com" in hostname.split(".")[:-1] else 0
    DomainInPaths = 1 if any(part == hostname.split(".")[0] for part in path.split("/")) else 0
    HttpsInHostname = 1 if "https" in hostname else 0
    HostnameLength = len(hostname)
    PathLength = len(path)
    QueryLength = len(query)
    DoubleSlashInPath = 1 if path.count("//") > 0 else 0
    NumSensitiveWords = len([w for w in ["secure", "account", "login", "update", "bank", "verify"] if w in url.lower()])
    EmbeddedBrandName = 1 if re.search(r"(paypal|amazon|google|apple|bank)", url.lower()) else 0
    PctExtHyperlinks = 0  # requires HTML parsing
    PctExtResourceUrls = 0  # requires HTML parsing
    ExtFavicon = 0
    InsecureForms = 0
    RelativeFormAction = 0
    ExtFormAction = 0
    AbnormalFormAction = 0
    PctNullSelfRedirectHyperlinks = 0
    FrequentDomainNameMismatch = 0
    FakeLinkInStatusBar = 0
    RightClickDisabled = 0
    PopUpWindow = 0
    SubmitInfoToEmail = 0
    IframeOrFrame = 0
    MissingTitle = 0
    ImagesOnlyInForm = 0
    SubdomainLevelRT = SubdomainLevel  # reuse
    UrlLengthRT = UrlLength
    PctExtResourceUrlsRT = 0
    AbnormalExtFormActionR = 0
    ExtMetaScriptLinkRT = 0
    PctExtNullSelfRedirectHyperlinksRT = 0

    # ------------------------------
    # Build feature vector (48 cols)
    # ------------------------------
    features = [
        NumDots, SubdomainLevel, PathLevel, UrlLength, NumDash, NumDashInHostname,
        AtSymbol, TildeSymbol, NumUnderscore, NumPercent, NumQueryComponents, NumAmpersand,
        NumHash, NumNumericChars, NoHttps, RandomString, IpAddress, DomainInSubdomains,
        DomainInPaths, HttpsInHostname, HostnameLength, PathLength, QueryLength,
        DoubleSlashInPath, NumSensitiveWords, EmbeddedBrandName, PctExtHyperlinks,
        PctExtResourceUrls, ExtFavicon, InsecureForms, RelativeFormAction, ExtFormAction,
        AbnormalFormAction, PctNullSelfRedirectHyperlinks, FrequentDomainNameMismatch,
        FakeLinkInStatusBar, RightClickDisabled, PopUpWindow, SubmitInfoToEmail,
        IframeOrFrame, MissingTitle, ImagesOnlyInForm, SubdomainLevelRT, UrlLengthRT,
        PctExtResourceUrlsRT, AbnormalExtFormActionR, ExtMetaScriptLinkRT,
        PctExtNullSelfRedirectHyperlinksRT
    ]

    return np.array(features)
