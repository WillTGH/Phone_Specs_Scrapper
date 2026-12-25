from lxml import html
from pathlib import Path
import re

#.py files
from date_dictionary import months_dict

def parse_release(text):
    m = re.search(r"(\d{4})(?:,\s*([A-Za-z]+)(?:\s+(\d{1,2}))?)?", text)
    if not m:
        return "Cancelled"
    year, month, day = m.groups()
    parts = [year]
    if month:
        # match on the first 3 letters, so "March", "Mar" and "Sept" all work
        num = next((v for k, v in months_dict.items()
                    if k[:3].lower() == month[:3].lower()), None)
        if num:
            parts.append(num)
            if day:
                parts.append(day.zfill(2))
    return "-".join(parts)

def detailed_level_parsing(html_content, phone_name):
    phone_specs = []

    # clear_output(wait=True) 
    
    # ?phone name
    # print(phone_name)
    phone_specs.append({"phone_name": phone_name})

    # ?release date
    release_date = html_content.xpath('//span[@data-spec="released-hl"]')
    release_date = release_date[0].text_content() if release_date else "No release date found"
    release_date = re.split(r"[.]", release_date if release_date != "No release date found" else release_date)
    release_date = [data for data in release_date if data not in ['Released', '']]
    # print(release_date) 
    phone_specs.append({"release_date": parse_release(release_date[0])})

    # ?network
    network = html_content.xpath('//a[@data-spec="nettech"]')
    network = network[0].text_content() if network else "No network found"
    # print(network)
    phone_specs.append({"network": network})

    # ?body
    # *dimensions
    body = html_content.xpath('//td[@data-spec="dimensions"]')
    body = body[0].text_content() if body else "No body dimensions found"
    if "unfolded" in body.lower() or "folded" in body.lower():
        body = re.split(r"(?=Folded)", body)
        body = [data for data in body if data not in ['Folded', 'Unfolded', '']]
    # print(body)
    phone_specs.append({"body": body})

    # *weight
    weight = html_content.xpath('//td[@data-spec="weight"]')
    weight = weight[0].text_content() if weight else "No weight found"
    # print(weight)
    phone_specs.append({"weight": weight})

    # *build
    build = html_content.xpath('//td[@data-spec="build"]')
    build = build[0].text_content() if build else "No build found"
    # print(build)
    phone_specs.append({"build": build})

    # *sim
    sim = html_content.xpath('//td[@data-spec="sim"]')
    sim = sim[0].text_content() if sim else "No sim found"
    sim = re.split(r"[·]", sim)
    sim = [data for data in sim if data not in ['']]
    # print(sim)
    phone_specs.append({"sim": sim[0]})

    # *other
    body_other = html_content.xpath('//td[@data-spec="bodyother"]')
    body_other = body_other[0].text_content() if body_other else "No other body found"
    # print(body_other)
    phone_specs.append({"body_other": body_other})

    # ?display
    # *type
    display_type = html_content.xpath('//td[@data-spec="displaytype"]')
    display_type = display_type[0].text_content() if display_type else "No display type found"
    # print(display_type)
    phone_specs.append({"display_type": display_type})

    # *size
    size = html_content.xpath('//td[@data-spec="displaysize"]')
    size = size[0].text_content() if size else "No display size found"
    # print(size)
    phone_specs.append({"size": size})

    #* resolution
    resolution = html_content.xpath('//td[@data-spec="displayresolution"]')
    resolution = resolution[0].text_content() if resolution else "No display resolution found"
    # print(resolution)
    phone_specs.append({"resolution": resolution})

    # *protection
    protection = html_content.xpath('//td[@data-spec="displayprotection"]')
    protection = protection[0].text_content() if protection else "No display protection found"
    # print(protection)
    phone_specs.append({"protection": protection})

    # *other
    display_other = html_content.xpath('//td[@data-spec="displayother"]')
    display_other = display_other[0].text_content() if display_other else "No other display found"
    # print(display_other)
    phone_specs.append({"display_other": display_other})

    # ?platform
    # *os
    os = html_content.xpath('//td[@data-spec="os"]')
    os = os[0].text_content() if os else "No os found"
    # print(os)
    phone_specs.append({"os": os})

    # *chipset
    chipset = html_content.xpath('//td[@data-spec="chipset"]')
    chipset = chipset[0].text_content() if chipset else "No chipset found"
    # print(chipset)
    phone_specs.append({"chipset": chipset})

    # *cpu
    cpu = html_content.xpath('//td[@data-spec="cpu"]')
    cpu = cpu[0].text_content() if cpu else "No cpu found"
    # print(cpu)
    phone_specs.append({"cpu": cpu})

    # *gpu
    gpu = html_content.xpath('//td[@data-spec="gpu"]')
    gpu = gpu[0].text_content() if gpu else "No gpu found"
    # print(gpu)
    phone_specs.append({"gpu": gpu})

    # ?memory
    # *card slot
    card_slot = html_content.xpath('//td[@data-spec="memoryslot"]')
    card_slot = card_slot[0].text_content() if card_slot else "No card slot found"
    # print(card_slot)
    phone_specs.append({"card_slot": card_slot})

    # *internal
    internal = html_content.xpath('//td[@data-spec="internalmemory"]')
    internal = internal[0].text_content() if internal else "No internal found"
    # print(internal)
    phone_specs.append({"internal": internal})

    # *other
    memory_other = html_content.xpath('//td[@data-spec="memoryother"]')
    memory_other = memory_other[0].text_content() if memory_other else "No other memory found"
    # print(memory_other)
    phone_specs.append({"memory_other": memory_other})

    # ?main camera
    # *main module
    main_module = html_content.xpath('//td[@data-spec="cam1modules"]')
    main_module = main_module[0].text_content() if main_module else "No main module found"
    # print(main_module)
    phone_specs.append({"main_module": main_module})

    # *features
    main_features = html_content.xpath('//td[@data-spec="cam1features"]')
    main_features = main_features[0].text_content() if main_features else "No main features found"
    # print(main_features)
    phone_specs.append({"main_features": main_features})

    # *video
    main_video = html_content.xpath('//td[@data-spec="cam1video"]')
    main_video = main_video[0].text_content() if main_video else "No main video found"
    # print(main_video)
    phone_specs.append({"main_video": main_video})

    # ?selfie camera
    # *selfie module
    selfie_module = html_content.xpath('//td[@data-spec="cam2modules"]')
    selfie_module = selfie_module[0].text_content() if selfie_module else "No selfie module found"
    # print(selfie_module)
    phone_specs.append({"selfie_module": selfie_module})

    # *features
    selfie_features = html_content.xpath('//td[@data-spec="cam2features"]')
    selfie_features = selfie_features[0].text_content() if selfie_features else "No selfie features found"
    # print(selfie_features)
    phone_specs.append({"selfie_features": selfie_features})

    # *video
    selfie_video = html_content.xpath('//td[@data-spec="cam2video"]')
    selfie_video = selfie_video[0].text_content() if selfie_video else "No selfie video found"
    # print(selfie_video)
    phone_specs.append({"selfie_video": selfie_video})

    # ?sound
    # *3.5mm jack
    jack_3_5mm = html_content.xpath('//td[@data-spec="jack"]')
    jack_3_5mm = jack_3_5mm[0].text_content() if jack_3_5mm else "No 3.5mm jack found"
    # print(jack_3_5mm)
    phone_specs.append({"jack_3_5mm": jack_3_5mm})

    # ?comms
    # *wlan
    wlan = html_content.xpath('//td[@data-spec="wlan"]')
    wlan = wlan[0].text_content() if wlan else "No wlan found"
    # print(wlan)
    phone_specs.append({"wlan": wlan})

    # *bluetooth
    bluetooth = html_content.xpath('//td[@data-spec="bluetooth"]')
    bluetooth = bluetooth[0].text_content() if bluetooth else "No bluetooth found"
    # print(bluetooth)
    phone_specs.append({"bluetooth": bluetooth})

    # *positioning
    positioning = html_content.xpath('//td[@data-spec="gps"]')
    positioning = positioning[0].text_content() if positioning else "No positioning found"
    # print(positioning)
    phone_specs.append({"positioning": positioning})

    # *nfc
    nfc = html_content.xpath('//td[@data-spec="nfc"]')
    nfc = nfc[0].text_content() if nfc else "No nfc found"
    # print(nfc)
    phone_specs.append({"nfc": nfc})

    # *radio
    radio = html_content.xpath('//td[@data-spec="radio"]')
    radio = radio[0].text_content() if radio else "No radio found"
    # print(radio)
    phone_specs.append({"radio": radio})

    # *usb
    usb = html_content.xpath('//td[@data-spec="usb"]')
    usb = usb[0].text_content() if usb else "No usb found"
    # print(usb)
    phone_specs.append({"usb": usb})

    # ?features
    # *sensors
    sensors = html_content.xpath('//td[@data-spec="sensors"]')
    sensors = sensors[0].text_content() if sensors else "No sensors found"
    # print(sensors)
    phone_specs.append({"sensors": sensors})

    # *other
    features_other = html_content.xpath('//td[@data-spec="featuresother"]')
    features_other = features_other[0].text_content() if features_other else "No other features found"
    # print(features_other)
    phone_specs.append({"features_other": features_other})

    # ?battery
    # *type
    battery_type = html_content.xpath('//td[@data-spec="batdescription1"]')
    battery_type = battery_type[0].text_content() if battery_type else "No battery type found"
    # print(battery_type)
    phone_specs.append({"battery_type": battery_type})

    # ?misc
    # *colors
    colors = html_content.xpath('//td[@data-spec="colors"]')
    colors = colors[0].text_content() if colors else "No colors found"
    # print(colors)
    phone_specs.append({"colors": colors})

    # *models
    models = html_content.xpath('//td[@data-spec="models"]')
    models = models[0].text_content() if models else "No models found"
    # print(models)
    phone_specs.append({"models": models})

    # *SAR
    sar = html_content.xpath('//td[@data-spec="sar-eu"]')
    sar = sar[0].text_content() if sar else "No SAR found"
    # print(sar)
    phone_specs.append({"sar": sar})

    # *price
    price = html_content.xpath('//td[@data-spec="price"]')
    price = price[0].text_content() if price else "No price found"
    # print(price)
    phone_specs.append({"price": price})

    return phone_specs

def surface_level_parsing(html_file):
    phone = []
    try:
        with open(html_file, 'r', encoding='utf-8') as f:
            html_content = f.read()

        tree = html.fromstring(html_content)
        # old xpath: '//div[@class="main main-review right l-box col"]'
        spec_list_html = tree.xpath('//div[@id="specs-list"]')[0] if type(tree.xpath('//div[@id="specs-list"]')) == list else tree.xpath('//div[@id="specs-list"]')
        
        phone_name = tree.xpath('//h1[@class="specs-phone-name-title"]')
        phone_name = phone_name[0].text_content() if phone_name else "No phone name found"
        
        return detailed_level_parsing(spec_list_html, phone_name)
    
    except Exception as e:
        # print(f"[ERROR] {html_file}: {e!r}")
        return None