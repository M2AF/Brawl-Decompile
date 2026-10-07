#include <so/so_module_accesser.h>
#include <ft/ft_common_data_accesser.h>
#include <ft/ft_kinetic_energy_motion.h>
#include <mt/mt_vector.h>
#include <so/article/so_generate_article_manage_module.h>
#include <so/controller/so_controller_module_impl.h>
#include <so/kinetic/so_kinetic_module_impl.h>
#include <so/posture/so_posture_module_impl.h>
#include <so/stageobject.h>
#include <so/status/so_status_module_impl.h>
#include <so/work/so_work_manage_module_impl.h>
#include <types.h>

class ftGamewatchStatusUniqProcessSpecialHiStart : public soStatusUniqProcess {
public:
    ftGamewatchStatusUniqProcessSpecialHiStart() { }
    virtual ~ftGamewatchStatusUniqProcessSpecialHiStart() { }
    virtual void exitStatus(soModuleAccesser* moduleAccesser, int nextStatus);
    virtual void execStatus(soModuleAccesser* moduleAccesser);
};

ftGamewatchStatusUniqProcessSpecialHiStart g_ftGamewatchStatusUniqProcessSpecialHiStart;

void ftGamewatchStatusUniqProcessSpecialHiStart::execStatus(soModuleAccesser* moduleAccesser) {
    soWorkManageModule& work = moduleAccesser->getWorkManageModule();
    soControllerModule& controller = moduleAccesser->getControllerModule();
    soPostureModule& posture = moduleAccesser->getPostureModule();
    soKineticModule& kinetic = moduleAccesser->getKineticModule();
    // Fighter-specific parameter block: word 0 is the stick dead zone, word 1
    // the tilt angle per unit of stick, word 2 a float restored on exit.
    float* params = reinterpret_cast<float*>(g_ftCommonDataAccesser.getData((ftKind)0x12)->m_84);
    if (work.isFlag(0x22000011)) {
        return;
    }
    float stickX = controller.getStickX();
    float tilt = __fabsf(stickX);
    if (tilt >= params[0]) {
        tilt -= params[0];
        // Tilt in degrees, away from the stick direction.
        float angle = tilt * (stickX > 0.0f ? -1.0f : 1.0f) * params[1];
        // The rotation is a temporary built by the outlined Vec3f constructor.
        posture.setRot(&Vec3f(angle, 0.0f, 0.0f), 0);
        posture.setStickLR(0.0f);
        posture.updateRotYLr();
        moduleAccesser->getStageObject().updateNodeSRT();
        ftKineticEnergyMotion& motion = dynamic_cast<ftKineticEnergyMotion&>(*kinetic.getEnergy(0));
        motion.m_rotation = 0.017453292f * angle;
        work.onFlag(0x22000011);
    }
}

void ftGamewatchStatusUniqProcessSpecialHiStart::exitStatus(soModuleAccesser* moduleAccesser, int nextStatus) {
    if (nextStatus == 0x19) {
        ftData* data = g_ftCommonDataAccesser.getData((ftKind)0x12);
        moduleAccesser->getWorkManageModule().setFloat(reinterpret_cast<float*>(data->m_84)[2], 0x11000000);
    }
    if (nextStatus != 0x117) {
        getGenerateArticleManageModule(moduleAccesser).vf44(2, 0);
    }
    moduleAccesser->getPostureModule().setRot(&Vec3f(0.0f, 0.0f, 0.0f), 0);
}
