# Parent column check, Euclid DR1 wide MER

I wanted to know whether the DR1 wide MER table has a parent column that could flag one galaxy cut into two catalogue sources. It has two, parent_id and parent_visnir, both described as the ID of the parent source of a deblended object. The table also has segmentation_map_id and deblended_flag.

I tested the tile cone at RA 49.078424, Dec -54.999986, radius 0.4 deg, with the usual cuts (flux_detection_total at least 3, vis_det=1, spurious_flag=0). That gave 12,881 sources. Non-deblended sources carry parent_id -1, not null. Only 4,435 have a real parent_id, exactly the ones with deblended_flag=1. parent_visnir is set for just 506.

I rebuilt the close pairs (0.3 to 2.0 arcsec, flux ratio at most 3) and got 128. Both members share a parent_id in 20 of 20 pairs at 0.3-1 arcsec, 31 of 31 at 1-1.5, and 76 of 77 at 1.5-2. No parent equalled the other member's object_id. parent_visnir matched in 1 pair out of 128.

So parent_id does not separate anything. It says two sources came out of one blend, and nearly every close pair did. The thumbnail look was about 45%, 30% and 18% one galaxy cut in two, and a column that is true for almost 100% in every bin cannot track that. As a control, pairs at 2-3 arcsec share a parent in 153 of 203, at 3-5 arcsec in 115 of 497, and at 5-10 arcsec in 88 of 1,969. It is a blend marker that falls with distance.

I did not check other tiles, so this is one tile only. I did not look at thumbnails of pairs without a shared parent, and I did not test segmentation_map_id or segmentation_area. I did not redo the counts without the flux and vis_det cuts.

For now parent_id is not usable as a one-galaxy flag. deblended_flag already tells me the same thing.
