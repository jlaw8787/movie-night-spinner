"""The outline of the boards, shared by the props and the line art."""
def hw(t):
    """half width of a shortboard: t 0 nose to 1 tail"""
    t=min(max(t,0),1);return max(.004,(1-(1-t/.53)**2.25)**.75) if t<.53 else 1-.68*((t-.53)/.47)**2.6
