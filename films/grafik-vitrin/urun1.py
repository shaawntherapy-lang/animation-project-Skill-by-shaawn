import cv2,numpy as np
S='/home/user/senfoni/u/'
for n in 'ampul goz gulsuyu gulyagi2 kopuk krem serum toner'.split():
    a=cv2.imread(S+n+'.png',-1); al=a[...,3]; m=(al<250).astype(np.uint8); band=cv2.dilate(255-(m*255),np.ones((25,25)))
    rgb=cv2.inpaint(a[...,:3],((m>0)&(band>0)).astype(np.uint8)*255,3,cv2.INPAINT_TELEA); cv2.imwrite(f'ara/p_{n}.png',rgb); cv2.imwrite(f'ara/a_{n}.png',al)
A='/home/user/animation-project-skill-by-shaawn/outputs/bevira/assets/all/ecobe-%s-vegan-ampoule-sheet-mask_1.jpg'
for n in ['aloe','cica','collagen','hyaluronic-acid']: cv2.imwrite(f'ara/p_mk-{n}.png',cv2.imread(A%n)[110:590,320:700])
