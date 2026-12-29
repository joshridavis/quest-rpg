namespace Quest.Core
{
    public static class Combat
    {
        public static int Damage(int attack, int defense)
        {
            int result = attack - defense;
            if(result < 1)
            {
                return 1;
            }
            else
            {
                return attack - defense;
            }
        }
    }
}
