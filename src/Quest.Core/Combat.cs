using System.Security.Cryptography.X509Certificates;

namespace Quest.Core
{
    public static class Combat
    {
        public const int minDamage = 1;
        public static int Damage(int attack, int defense)
        {
            int result = attack - defense;
            if(result < minDamage)
            {
                return minDamage;
            }
            else
            {
                return attack - defense;
            }
        }
    }
}
