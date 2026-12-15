#!/usr/bin/env python3
"""
Kumbh 2027 articles batch (PR E): five new pages and an area-by-area table on the existing where-to-stay guide.

Editorial batch 01 (p8 to p13) adds six evergreen guides under /blog/; batch 02 (p14 to p20) adds seven more; batch 03 (p21 to p27) adds seven more; batch 04 (p28 to p34) adds seven more; batch 05 (p35 to p41) adds seven more; batch 06 (p42 to p48) adds seven more; batch 07 (p49 to p55) adds seven more.

    /blog/dharamshalas-ashrams-nashik-kumbh-2027/
    /blog/hotels-near-trimbakeshwar/
    /kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/
    /discover-nashik/kushavarta-kund/
    /kumbh-mela-2027/elderly-children-wheelchair-guide/
    + a marked block on /blog/where-to-stay-nashik-kumbh-mela/ (URL unchanged, existing text kept)

Every status chip is read from data/facts.json. Hero images are wired in when the file exists under nashiktourism/img/;
a missing file is listed at the end of the run, never linked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from articles import (kit, parvakal, p1_dharamshalas, p2_hotels_trimbak, p3_where_to_stay, p4_ramkund_or_trimbak, p5_kushavarta, p6_elderly, p7_things_to_do_trimbak,  # noqa: E402
                      p8_heritage, p9_misal, p10_pandavleni_history, p11_anjaneri, p12_airport_to_city, p13_grape_harvest,
                      p14_kalpavas, p15_gargoti, p16_chivda, p17_kalaram, p18_nandur, p19_citilinc, p20_ram_rath,
                      p21_nagar_pradakshina, p22_yeola_paithani, p23_lasalgaon, p24_deolali, p25_salher, p26_train, p27_theatre,
                      p28_genealogy, p29_saptashrungi, p30_khandeshi, p31_phalke, p32_ramshej, p33_pune_bus, p34_marathi_day,
                      p35_mangi_tungi, p36_dhamma_giri, p37_sweets, p38_naroshankar, p39_mamdapur, p40_kasara, p41_bohada,
                      p42_flag, p43_coin_museum, p44_upvas, p45_rang_mahal, p46_someshwar, p47_shirdi_bus, p48_dev_deepawali,
                      p49_kapaleshwar, p50_muktidham, p51_vada_pav, p52_gondeshwar, p53_dhodap, p54_saputara_bus, p55_rahad,
                      p56_harihar, p57_sita_gufa, p58_gangapur, p59_name_origin, p60_mumbai_car, p61_cafes, p62_shopping,
                      p63_dugarwadi, p64_tringalwadi, p65_thali, p66_photography, p67_couples, p68_surat,
                      p69_wine, p70_silver, p71_tambat, p72_fireflies, p73_night)

PAGES = [p1_dharamshalas, p2_hotels_trimbak, p4_ramkund_or_trimbak, p5_kushavarta, p6_elderly, p7_things_to_do_trimbak,
         # editorial batch 01 (11 Dec 2026): heritage day trips, misal, Pandavleni history, Anjaneri, airport to city, grape harvest
         p8_heritage, p9_misal, p10_pandavleni_history, p11_anjaneri, p12_airport_to_city, p13_grape_harvest,
         p14_kalpavas, p15_gargoti, p16_chivda, p17_kalaram, p18_nandur, p19_citilinc, p20_ram_rath,
         p21_nagar_pradakshina, p22_yeola_paithani, p23_lasalgaon, p24_deolali, p25_salher, p26_train, p27_theatre,
         p28_genealogy, p29_saptashrungi, p30_khandeshi, p31_phalke, p32_ramshej, p33_pune_bus, p34_marathi_day,
         p35_mangi_tungi, p36_dhamma_giri, p37_sweets, p38_naroshankar, p39_mamdapur, p40_kasara, p41_bohada,
         p42_flag, p43_coin_museum, p44_upvas, p45_rang_mahal, p46_someshwar, p47_shirdi_bus, p48_dev_deepawali,
         p49_kapaleshwar, p50_muktidham, p51_vada_pav, p52_gondeshwar, p53_dhodap, p54_saputara_bus, p55_rahad,
         p56_harihar, p57_sita_gufa, p58_gangapur, p59_name_origin, p60_mumbai_car, p61_cafes, p62_shopping,
         p63_dugarwadi, p64_tringalwadi, p65_thali, p66_photography, p67_couples, p68_surat,
         p69_wine, p70_silver, p71_tambat, p72_fireflies, p73_night]


def main():
    for m in PAGES:
        kit.build(m.SPEC)
        print("  built " + m.SPEC["path"])
    p3_where_to_stay.run()
    print("  updated " + p3_where_to_stay.PATH)
    parvakal.run()
    print("  updated " + parvakal.PATH + " (the Authority's Parvakal Muhurat dates)")
    for path, img in kit.MISSING:
        print("  MISSING IMAGE %s -> %s (page renders without a hero until the file is added)" % (path, img))


if __name__ == "__main__":
    main()
