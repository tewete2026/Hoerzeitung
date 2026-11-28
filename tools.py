import os, random
from math import floor
from flask import current_app
from mutagen.mp3 import MP3
from mutagen.id3 import CHAP, TIT2, TLEN, COMM, TXXX, ID3, TPE1, TDRC, TALB, TCON, APIC, TRCK, CTOC, CTOCFlags
from sox import file_info as audio_info

''' mutagen.id3.Encoding.UTF8 has the value 3 so I presume that encoding=3 forces utf-8 encoding.
    # Encoding the string to UTF-16
    utf16_encoded = text.encode('utf-16')
'''

def getMP3Info(rawname:str):
    ts = current_app.config["TS"]
    result = {'title':'', 'tlen':0, 'albumid':0, 'chapterid':0, 'supporter':'', 'author':'', 'team':0, 'license':'', 'licenseallowed':0, 'sourcedate':'0000-00-00', 'track':0, 'description':'', 'reader':''}
    result['chapter_dict'] = {}
    result['image_dict'] = {}
    # audio = MP3(current_app.instance_path + "/" + mp3, ID3=EasyID3)
    audio = MP3(rawname)
    current_app.logger.debug(rawname)
    for key in audio.keys():
        cont = audio.get(key)
        current_app.logger.debug((key, type(cont)))
        if key == 'TIT2':
            title = cont.text[0]
            current_app.logger.debug("%s, %s", title, cont.encoding)
            result['title'] = title
        elif key == 'TLEN':
            tlen = float(cont.text[0])
            current_app.logger.debug("%s, %s", tlen, cont.encoding)
            result['tlen'] = tlen
        elif key[:5] == 'CTOC:':
            current_app.logger.debug("child_element_ids=%s, flags=%s, element_id=%s", cont.child_element_ids, cont.flags, cont.element_id)
            for elem in cont.child_element_ids:
                chap_key = 'CHAP:' + elem
                chap = audio.get(chap_key)
                result['chapter_dict'].update({chap.element_id:(chap.sub_frames['TIT2'].text[0], chap.start_time, chap.end_time, getTimeFormat(chap.start_time/1000), getTimeFormat(chap.end_time/1000))})
        elif key[:5] == 'CHAP:':
            current_app.logger.debug("element_id=%s, start=%s, end=%s", cont.element_id, cont.start_time, cont.end_time)
            for sub in cont.sub_frames:
                tit2 = cont.sub_frames[sub]
                tit2_text = tit2.text[0]
                current_app.logger.debug("sub_frame=%s,%s,%s", tit2_text, tit2.encoding, type(tit2))
        elif key[:5] == 'TXXX:':
            if cont.desc == 'AlbumId':
                albumid = cont.text[0]
                result['albumid'] = albumid
            elif cont.desc == 'ChapterId':
                chapterid = cont.text[0]
                result['chapterid'] = cont.text[0]
            elif cont.desc == 'Author':
                result['author'] = cont.text[0]
            elif cont.desc == 'Supporter':
                result['supporter'] = cont.text[0]
            elif cont.desc == 'Team':
                result['team'] = cont.text[0]
            elif cont.desc == 'License':
                result['license'] = cont.text[0]
            elif cont.desc == 'LicenseAllowed':
                result['licenseallowed'] = cont.text[0]
            elif cont.desc == 'SourceDate':
                result['sourcedate'] = cont.text[0]
            elif cont.desc == 'Reader':
                result['reader'] = cont.text[0]
            current_app.logger.debug("%s, %s", cont.text[0], cont.encoding)
        elif key == 'TPE1':
            current_app.logger.debug("%s, %s", cont.text[0], cont.encoding)
        elif key == 'TRCK':
            track = cont.text[0]
            result['track'] = track
            current_app.logger.debug("%s, %s", cont.text[0], cont.encoding)
        elif key == 'TDRC':
            current_app.logger.debug("%s, %s", cont.text[0], cont.encoding)
        elif key == 'TCON':
            current_app.logger.debug("%s, %s", cont.text[0], cont.encoding)
        elif key == 'TSSE':
            current_app.logger.debug("%s, %s", cont.text[0], cont.encoding)
        elif key == 'TENC':
            current_app.logger.debug("%s, %s", cont.text[0], cont.encoding)
        elif key == 'TALB':
            current_app.logger.debug("%s, %s", cont.text[0], cont.encoding)
        elif key == 'TYER':
            current_app.logger.debug("%s, %s", cont.text[0], cont.encoding)
        elif key[:5] == 'COMM:':
            current_app.logger.debug("%s, %s, %s, %s", cont.text[0], cont.desc, cont.lang, cont.encoding)
            if not cont.desc and (cont.desc == "summary" and cont.lang == "ger" or cont.lang == "eng"):
                result['description'] = cont.text[0]
        elif key[:5] == 'APIC:':
            current_app.logger.debug("Mime: %s, Desc: %s, Len: %s", cont.mime, cont.desc, len(cont.data))
            result['image_dict'].update({'mime': cont.mime})
            result['image_dict'].update({'desc': cont.desc})
            result['image_dict'].update({'data': cont.data})
    chapter = ""
    counter = 1
    for key, (text, start, end, start_timefmt, end_timefmt) in result['chapter_dict'].items():
        chapter += "{0:02}. {1} [{2}-{3}]<br>".format(counter, text, start_timefmt, end_timefmt)
        counter += 1
    result['length'] = os.stat(rawname).st_size
    result['published'] = ts.fromtimestamp(os.stat(rawname).st_mtime)
    result['chapter'] = chapter
    return result


def setMp3Info(rawname:str, fields:tuple, keep_chaps:bool=True):
    ts = current_app.config["TS"]
    audio = ID3(rawname)
    playtime = round(audio_info.duration(rawname) * 1000) # ganzzahlig Millisekunden
    if not keep_chaps:
        audio.delall('CHAP')
        audio.delall('CTOC')
        audio.delall('COMM')
        audio.delall('APIC')
        audio.delall('TXXX')
    audio.add(TIT2(text=[fields[0]], encoding=3)) # Titel / Encoding 3 = UTF-8
    audio.add(COMM(desc="summary", lang='ger', text=[fields[1]], encoding=3)) # Beschreibung
    audio.add(TDRC(text=[fields[2]], encoding=3)) # Produktionsdatum
    audio.add(TXXX(desc="Supporter", text=[fields[3]], encoding=3)) # Techniker
    audio.add(TXXX(desc="Team", text=[fields[4]], encoding=3)) # Team
    audio.add(TLEN(text=[str(playtime)], encoding=3)) # Spiellänge in Millisekunden
    with open(fields[5], mode='rb') as image_file:
        audio.add(APIC(mime='image/jpeg', desc='CoverImage', data=image_file.read())) # Cover Foto
    audio.add(TXXX(desc="AlbumId", text=[fields[6]], encoding=3)) # Album-ID
    audio.add(TPE1(text=["DRK-OV-Norderstedt"], encoding=3)) # Künstler
    audio.add(TALB(text=["Hörzeitung DRK-Norderstedt"], encoding=3)) # Album
    audio.add(TCON(text=["Podcast"], encoding=3)) # Genre
    audio.save()
    # Datum aus der Erfassung in Audio-Datei schreiben (atime + mtime)
    t = ts.totimestamp(fields[2]) # Konvertieren von ISO-Format zu float
    os.utime(rawname, (t, t))


def setMp3Chapter(rawname:str, basemedia:str, fields:tuple, keep_chaps:bool=False, chg_basechap:bool=True, ctoc_id:str=None):
    ts = current_app.config["TS"]
    baseaudio = ID3(basemedia)
    basemtime = os.stat(basemedia).st_mtime
    ctoc_key = 'CTOC:toc'
    base_ctoc = baseaudio.get(ctoc_key)
    playtime = round(audio_info.duration(rawname) * 1000) # ganzzahlig Millisekunden
    if base_ctoc is None:
        next_toc = 'chp0'
        size = 0
        starttime = 0
        endtime = playtime
        # Neues Inhaltsverzeichnis anlegen
        base_ctoc = CTOC(element_id='toc', flags=CTOCFlags.TOP_LEVEL | CTOCFlags.ORDERED, child_element_ids=[next_toc])
        baseaudio.add(base_ctoc)
    else:
        if ctoc_id is None:
            # Neues Kapitel ins Album schreiben:
            element_ids = base_ctoc.child_element_ids
            last_chap = baseaudio.get('CHAP:' + element_ids[-1])
            if last_chap is None:
                starttime = 0
                endtime = playtime
            else:
                starttime = last_chap.end_time # end_time ist hier gewünscht
                endtime = starttime + playtime # vorherige end_time + neue playtime
            size = len(element_ids)
            next_toc = 'chp' + str(size)
            element_ids.append(next_toc)
            next_chap = CHAP(element_id=next_toc, start_time=starttime, end_time=endtime, sub_frames=[TIT2(text=[fields[0]], encoding=3)])
            baseaudio.add(next_chap)
        else:
            last_chap = baseaudio.get('CHAP:' + ctoc_id)
            if last_chap is not None:
                last_chap.sub_frames=[TIT2(text=[fields[0]], encoding=3)]
    audio = ID3(rawname)
    if not keep_chaps:
        audio.delall('CHAP')
        audio.delall('CTOC')
        audio.delall('COMM')
        audio.delall('APIC')
        audio.delall('TXXX')
    audio.add(TIT2(text=[fields[0]], encoding=3)) # Titel / Encoding 3 = UTF-8
    audio.add(COMM(desc="summary", lang='ger', text=[fields[1]], encoding=3)) # Beschreibung
    audio.add(TDRC(text=[fields[2]], encoding=3)) # Produktionsdatum
    audio.add(TXXX(desc="Author", text=[fields[3]], encoding=3)) # Autor
    audio.add(TXXX(desc="License", text=[fields[4]], encoding=3)) # Urheber
    audio.add(TXXX(desc="Reader", text=[fields[5]], encoding=3)) # Vorleser
    audio.add(TXXX(desc="LicenseAllowed", text=[fields[6]], encoding=3)) # Vorleser
    with open(fields[7], mode='rb') as image_file:
       audio.add(APIC(mime='image/jpeg', desc='CoverImage', data=image_file.read())) # Cover Foto
    audio.add(TXXX(desc="ChapterId", text=[fields[8]], encoding=3)) # Chapter-ID
    audio.add(TXXX(desc="AlbumId", text=[fields[9]], encoding=3)) # Album-ID
    audio.add(TXXX(desc="SourceDate", text=[fields[10]], encoding=3)) # Veröffentlichungsdatum der Quelle
    audio.add(TALB(text=[fields[11]], encoding=3)) # Album
    audio.add(TRCK(text=[fields[12]], encoding=3)) # Track-Nummer
    audio.add(TLEN(text=[str(playtime)], encoding=3)) # Spiellänge in Millisekunden
    audio.add(TPE1(text=["DRK-OV-Norderstedt"], encoding=3)) # Künstler
    audio.add(TCON(text=["Podcast"], encoding=3)) # Genre
    audio.save()
    # Datum in Audio-Datei schreiben (atime + mtime)
    t = ts.totimestamp(fields[2]) # Konvertieren von ISO-Format zu float
    os.utime(rawname, (t, t))
    if chg_basechap: 
        baseaudio.save()
        os.utime(basemedia, (basemtime, basemtime)) # Dateidatum wiederherstellen, da audio.save() das Datum ändert.
    rc_code = {}
    rc_code['track'] = audio.get('TRCK').text[0]
    rc_code['chapterid'] = audio.get('TXXX:ChapterId').text[0]
    rc_code['albumid'] = audio.get('TXXX:AlbumId').text[0]
    rc_code['duration'] = audio.get('TLEN').text[0]
    return rc_code


def setMp3AlbumChap(basemedia:str, fields:list):
    ts = current_app.config["TS"]
    basemtime = os.stat(basemedia).st_mtime
    baseaudio = ID3(basemedia)
    baseaudio.delall('CHAP')
    baseaudio.delall('CTOC')
    toc_element_ids = []
    step = 0
    for tagentry in fields:
        # Neues Kapitel ins Album schreiben:
        next_toc = 'chp' + str(step)
        next_chap = CHAP(element_id=next_toc, start_time=tagentry['start'], end_time=tagentry['ende'], sub_frames=[TIT2(text=[tagentry['desc']], encoding=3)])
        baseaudio.add(next_chap)
        toc_element_ids.append(next_toc)
        step += 1
        current_app.logger.debug("%s, %s, %s, %s", next_toc, tagentry['desc'], tagentry['start'], tagentry['ende'])
    # Neues Inhaltsverzeichnis anlegen
    base_ctoc = CTOC(element_id='toc', flags=CTOCFlags.TOP_LEVEL | CTOCFlags.ORDERED, child_element_ids=toc_element_ids)
    baseaudio.add(base_ctoc)
    baseaudio.save()
    os.utime(basemedia, (basemtime, basemtime)) # Dateidatum wiederherstellen, da audio.save() das Datum ändert.


def getMpegInfo(rawname:str):
    sekunden = audio_info.duration(rawname)
    return (os.stat(rawname).st_size, getTimeFormat(sekunden))


def getTimeFormat(sekunden:float):
    if sekunden is None: sekunden = 0.00
    minuten = floor(sekunden / 60) # Abrunden
    rest_minuten = round(sekunden % 60) # Aufrunden
    if rest_minuten > 59:
        minuten += 1
        rest_minuten = 0
    result = "{0:02.0f}:{1:02.0f}".format(minuten, rest_minuten)
    return result


def calcFileName(fname:str, path:str=None, guest:bool=False):
    if not path: path = "/long"
    if not guest:
        if fname.startswith('B!'):
            path = "/bonus/"
            fname = fname[2:]
        elif fname.startswith('P!'):
            path = "/preload/"
            fname = fname[2:]
        else:
            file_arr = fname.split('!')
            if len(file_arr) > 1:
                path = "/archive/" + file_arr[0]
                fname = file_arr[1]
    file_arr = fname.split(',')
    if len(file_arr) > 1:
        path += "/" + file_arr[0]
        fname = file_arr[1]
    return (path, fname)


def generateCode(prefix:str):
    chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ123456789'
    chars_list = list(chars)
    code = ''
    for z in range(1, 5):
        code += "".join(random.sample(chars_list, 4))
        if z < 4: code += '-'
    return str(prefix) + code

"""
 Source - https://stackoverflow.com/a/168580
 Posted by efotinis
 Retrieved 2026-10-20, License - CC BY-SA 2.5
 First, we build a list of the file names. isfile() is used to skip directories; it can be omitted if directories should be included. 
 Then, we sort the list in-place, using the modify date as the key.
"""
def listDirSorted(dirpath, reverse=False):
    # a = [s for s in os.listdir(dirpath)
        #  if os.path.isfile(os.path.join(dirpath, s))]
    a:list = os.listdir(dirpath)
    a.sort(key=lambda s: os.path.getmtime(os.path.join(dirpath, s)), reverse=reverse)
    return a
