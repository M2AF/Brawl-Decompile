#include <so/so_module_accesser.h>
#include <ft/ft_kinetic_energy_motion.h>
#include <ft/ft_kinetic_energy_stop.h>
#include <ft/ft_wario.h>
#include <mt/mt_vector.h>
#include <so/controller/so_controller_module_impl.h>
#include <so/kinetic/so_kinetic_module_impl.h>
#include <so/posture/so_posture_module_impl.h>
#include <so/stageobject.h>
#include <so/status/so_status_module_impl.h>
#include <types.h>

class ftWarioStatusUniqProcessSpecialHiJump : public soStatusUniqProcess {
public:
    ftWarioStatusUniqProcessSpecialHiJump() { }
    virtual ~ftWarioStatusUniqProcessSpecialHiJump() { }
    virtual void initStatus(soModuleAccesser* moduleAccesser);
    virtual void exitStatus(soModuleAccesser* moduleAccesser, int nextStatus);
};

ftWarioStatusUniqProcessSpecialHiJump g_ftWarioStatusUniqProcessSpecialHiJump;

void ftWarioStatusUniqProcessSpecialHiJump::initStatus(soModuleAccesser* moduleAccesser) {
    soControllerModule& controller = moduleAccesser->getControllerModule();
    soKineticModule& kinetic = moduleAccesser->getKineticModule();
    soPostureModule& posture = moduleAccesser->getPostureModule();
    float* params;
    if (moduleAccesser->getStageObject().soGetSubKind() == 0x15) {
        params = dynamic_cast<ftWario&>(moduleAccesser->getStageObject()).getStatusParamHolder()->m_params;
    } else {
        params = dynamic_cast<ftWarioMan&>(moduleAccesser->getStageObject()).getStatusParamHolder()->m_params;
    }
    kinetic.changeKinetic(0x12, moduleAccesser);
    float stickX = controller.getStickX();
    float lr = posture.getLr();
    float lrSign = lr < 0.0f ? -1 : 1;
    float stickSign = stickX < 0.0f ? -1 : 1;
    // Stick tilt toward the facing direction leans the jump (degrees to radians).
    float lean = 0.017453292f * (stickSign == lrSign ? params[0x10 / 4] * stickX : 0.0f);
    dynamic_cast<ftKineticEnergyMotion&>(*kinetic.getEnergy(0)).m_rotation = -lean;
}

void ftWarioStatusUniqProcessSpecialHiJump::exitStatus(soModuleAccesser* moduleAccesser, int nextStatus) {
    if (nextStatus != 0x10) {
        return;
    }
    soKineticModule& kinetic = moduleAccesser->getKineticModule();
    soPostureModule& posture = moduleAccesser->getPostureModule();
    float* params;
    if (moduleAccesser->getStageObject().soGetSubKind() == 0x15) {
        params = dynamic_cast<ftWario&>(moduleAccesser->getStageObject()).getStatusParamHolder()->m_params;
    } else {
        params = dynamic_cast<ftWarioMan&>(moduleAccesser->getStageObject()).getStatusParamHolder()->m_params;
    }
    Vec2f speed(params[0x14 / 4] * posture.getLr(), params[0x18 / 4]);
    kinetic.changeKinetic(0x32, moduleAccesser);
    ftKineticEnergyStop* stop = &dynamic_cast<ftKineticEnergyStop&>(*kinetic.getEnergy(3));
    stop->resetEnergy(0x16, &speed, &Vec3f(0.0f, 0.0f, 0.0f), moduleAccesser);
    stop->enable();
}
